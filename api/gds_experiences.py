"""Neo4j GDS 算法体验：HTTP 路由 + 执行引擎。

算法定义按目录解耦存放于 ``api/gds_algorithms/<category>/<algorithm_id>/plan.py``，
由 :func:`gds_experience_loader.load_experience_registry` 加载。

路由：POST /v1/gds/<category>/<algorithm_id>（category 与 ``gds_catalog.json`` 一致）。
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Callable

from fastapi import FastAPI, HTTPException
from neo4j.graph import Node, Path as Neo4jPath, Relationship

from gds_experience_loader import load_experience_registry
from gds_experience_types import ExperiencePlan


def _catalog_path() -> Path:
    p1 = Path(__file__).resolve().parent / "docs" / "algorithms" / "gds_catalog.json"
    p2 = Path(__file__).resolve().parents[1] / "docs" / "algorithms" / "gds_catalog.json"
    if p1.is_file():
        return p1
    return p2


def catalog_algorithm_ids() -> tuple[str, ...]:
    path = _catalog_path()
    if not path.is_file():
        return ()
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        return ()
    return tuple(str(x["id"]) for x in data if isinstance(x, dict) and x.get("id"))


def _catalog_id_to_category() -> dict[str, str]:
    path = _catalog_path()
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        return {}
    return {str(x["id"]): str(x["category"]) for x in data if isinstance(x, dict) and x.get("id") and x.get("category")}


def graph_name_for(algorithm_id: str) -> str:
    safe = re.sub(r"[^a-zA-Z0-9_]", "_", algorithm_id)
    return "exp_" + safe


def _drop_graph(session, name: str) -> None:
    row = session.run(
        "CALL gds.graph.list() YIELD graphName RETURN collect(graphName) AS names"
    ).single()
    names = (row.get("names") if row else None) or []
    if name in names:
        session.run("CALL gds.graph.drop($n) YIELD graphName RETURN graphName", {"n": name})


def _jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if isinstance(value, list):
        return [_jsonable(x) for x in value]
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, Neo4jPath):
        return {
            "nodes": [_jsonable(n) for n in value.nodes],
            "relationships": [type(r).__name__ for r in value.relationships],
        }
    if isinstance(value, Node):
        return {**dict(value), "labels": list(value.labels)}
    if isinstance(value, Relationship):
        return {"type": value.type, "properties": _jsonable(dict(value))}
    return str(value)


def _records(result) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for record in result:
        row: dict[str, Any] = {}
        for k in record.keys():
            row[k] = _jsonable(record[k])
        out.append(row)
    return out


EXPERIENCE_REGISTRY: dict[str, ExperiencePlan] = load_experience_registry(
    catalog_id_to_category=_catalog_id_to_category(),
)


def _ensure_registry_complete() -> None:
    expected = set(catalog_algorithm_ids())
    got = set(EXPERIENCE_REGISTRY)
    if not expected:
        return
    if expected != got:
        missing = sorted(expected - got)
        extra = sorted(got - expected)
        raise RuntimeError(
            "GDS 体验注册表与 gds_catalog.json 不一致。"
            f" Missing={missing} Extra={extra}。"
            "请检查 api/gds_algorithms/ 下是否每个算法均有 plan.py。"
        )


_ensure_registry_complete()


def run_experience_session(session, algorithm_id: str) -> dict[str, Any]:
    plan = EXPERIENCE_REGISTRY.get(algorithm_id)
    if plan is None:
        raise KeyError(algorithm_id)
    demo = algorithm_id
    g = graph_name_for(algorithm_id)

    if plan.mode == "info_only":
        return {
            "algorithm_id": algorithm_id,
            "graph": None,
            "mode": plan.mode,
            "info": plan.info or {},
            "records": [],
        }

    if plan.seed:
        session.run(plan.seed, {"demo": demo})

    if plan.mode == "cypher_only":
        rows = session.run(plan.main, {"demo": demo, "g": g})
        return {
            "algorithm_id": algorithm_id,
            "graph": None,
            "mode": plan.mode,
            "records": _records(rows),
        }

    _drop_graph(session, g)
    if plan.project:
        session.run(plan.project, {"demo": demo, "g": g})

    for q in plan.pre:
        session.run(q, {"demo": demo, "g": g})

    if plan.mode == "graphsage":
        model = "exp_graphsage_" + re.sub(r"[^a-zA-Z0-9_]", "_", algorithm_id)
        try:
            session.run("CALL gds.model.drop($m)", {"m": model})
        except Exception:
            pass
        session.run(
            "CALL gds.degree.mutate($g, { mutateProperty: 'deg' }) YIELD nodePropertiesWritten",
            {"g": g},
        )
        session.run(
            "CALL gds.beta.graphSage.train($g, { modelName: $m, featureProperties: ['deg'], embeddingDimension: 4, randomSeed: 1 })",
            {"g": g, "m": model},
        )
        rows = session.run(
            "CALL gds.beta.graphSage.stream($g, { modelName: $m }) YIELD nodeId, embedding "
            "RETURN gds.util.asNode(nodeId).name AS name, embedding ORDER BY name",
            {"g": g, "m": model},
        )
        return {
            "algorithm_id": algorithm_id,
            "graph": g,
            "mode": plan.mode,
            "modelName": model,
            "records": _records(rows),
        }

    rows = session.run(plan.main, {"demo": demo, "g": g})
    return {"algorithm_id": algorithm_id, "graph": g, "mode": plan.mode, "records": _records(rows)}


def run_gds_experience(driver, algorithm_id: str, catalog_row: dict[str, Any] | None) -> dict[str, Any]:
    try:
        with driver.session() as session:
            payload = run_experience_session(session, algorithm_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Unknown algorithm id") from None
    except Exception as e:  # noqa: BLE001
        raise HTTPException(status_code=400, detail=str(e)) from e

    out: dict[str, Any] = {
        "algorithm_id": algorithm_id,
        "graph": payload.get("graph"),
        "mode": payload.get("mode"),
        "records": payload.get("records", []),
    }
    if payload.get("info") is not None:
        out["info"] = payload["info"]
    if payload.get("modelName"):
        out["modelName"] = payload["modelName"]
    if catalog_row:
        out["catalog"] = {
            "name_zh": catalog_row.get("name_zh"),
            "name_en": catalog_row.get("name_en"),
            "category": catalog_row.get("category"),
            "scenarios_zh": catalog_row.get("scenarios_zh"),
            "official_url": catalog_row.get("official_url"),
        }
    return out


def register_gds_experience_routes(app: FastAPI, driver_getter: Callable[[], Any]) -> None:
    ids = catalog_algorithm_ids()
    if not ids:
        return

    def _catalog_map() -> dict[str, dict[str, Any]]:
        path = _catalog_path()
        if not path.is_file():
            return {}
        data = json.loads(path.read_text(encoding="utf-8"))
        return {str(x["id"]): x for x in data if isinstance(x, dict) and x.get("id")}

    cmap = _catalog_map()

    for aid in ids:
        row = cmap.get(aid) or {}
        category = row.get("category")
        if not category or not isinstance(category, str):
            raise RuntimeError(f"gds_catalog.json 条目 {aid!r} 缺少有效 category 字段")
        if not re.fullmatch(r"[a-z0-9-]+", category):
            raise RuntimeError(f"gds_catalog.json 中 {aid!r} 的 category={category!r} 含非法字符，无法用作 URL 段")

        def make_endpoint(algorithm_id: str = aid):
            def _endpoint() -> dict[str, Any]:
                drv = driver_getter()
                if drv is None:
                    raise HTTPException(status_code=503, detail="Neo4j driver not initialized")
                r = cmap.get(algorithm_id)
                return run_gds_experience(drv, algorithm_id, r)

            return _endpoint

        cat = category
        app.add_api_route(
            f"/v1/gds/{cat}/{aid}",
            make_endpoint(),
            methods=["POST"],
            summary=f"体验算法：{row.get('name_zh') or aid}",
            tags=["GDS 算法体验", cat],
            name=f"gds_{re.sub(r'[^0-9a-zA-Z_]', '_', cat)}__{re.sub(r'[^0-9a-zA-Z_]', '_', aid)}",
        )
