"""Neo4j 图算法验证用 FastAPI 网关：执行 Cypher / 内置 GDS PageRank 演示。

面向本地开发：未做生产级鉴权与查询审计。若要对 AI 暴露，建议在网关外加鉴权、
限流与仅允许白名单过程/语句。"""

from __future__ import annotations

import json
import logging
import time
from contextlib import asynccontextmanager
from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from neo4j import GraphDatabase
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from gds_experiences import register_gds_experience_routes

logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    neo4j_uri: str = Field(default="bolt://localhost:7687")
    neo4j_user: str = Field(default="neo4j")
    neo4j_password: str = Field(default="changeme")

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
_driver: Any = None


def _connect_driver(max_attempts: int = 45, delay_s: float = 2.0):
    global _driver
    auth = (settings.neo4j_user, settings.neo4j_password)
    last_err: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            drv = GraphDatabase.driver(settings.neo4j_uri, auth=auth)
            drv.verify_connectivity()
            _driver = drv
            logger.info("Connected to Neo4j on attempt %s", attempt)
            return
        except Exception as e:  # noqa: BLE001 - startup retry
            last_err = e
            logger.warning("Neo4j not ready (%s/%s): %s", attempt, max_attempts, e)
            time.sleep(delay_s)
    raise RuntimeError(f"Could not connect to Neo4j: {last_err}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    _connect_driver()
    yield
    global _driver
    if _driver is not None:
        _driver.close()
        _driver = None


app = FastAPI(title="Neo4j GDS Demo API", lifespan=lifespan)

register_gds_experience_routes(app, lambda: _driver)


@lru_cache(maxsize=1)
def _load_gds_catalog() -> tuple[dict[str, Any], ...]:
    """Load algorithms from docs/algorithms/gds_catalog.json (Docker 与本地仓库布局均支持)。"""
    candidates = (
        Path(__file__).resolve().parent / "docs" / "algorithms" / "gds_catalog.json",
        Path(__file__).resolve().parents[1] / "docs" / "algorithms" / "gds_catalog.json",
    )
    for path in candidates:
        if path.is_file():
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return tuple(item for item in data if isinstance(item, dict))
    return ()


def _records_to_list(result) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for record in result:
        row: dict[str, Any] = {}
        for key in record.keys():
            row[key] = record[key]
        out.append(row)
    return out


class CypherRequest(BaseModel):
    query: str = Field(..., min_length=1, description="Cypher 语句")
    parameters: dict[str, Any] = Field(default_factory=dict)


@app.get("/health")
def health():
    if _driver is None:
        raise HTTPException(status_code=503, detail="Neo4j driver not initialized")
    try:
        _driver.verify_connectivity()
        return {"status": "ok", "neo4j": "reachable"}
    except Exception as e:  # noqa: BLE001
        raise HTTPException(status_code=503, detail=f"Neo4j unreachable: {e}") from e


@app.post("/v1/cypher")
def run_cypher(body: CypherRequest):
    """执行任意 Cypher（本地验证用）。生产环境请改为白名单或固定过程调用。"""
    if _driver is None:
        raise HTTPException(status_code=503, detail="Neo4j driver not initialized")
    try:
        with _driver.session() as session:
            result = session.run(body.query, body.parameters)
            return {"records": _records_to_list(result)}
    except Exception as e:  # noqa: BLE001
        raise HTTPException(status_code=400, detail=str(e)) from e


@app.post("/v1/demo/seed")
def demo_seed():
    """写入简单 Person-KNOWS 图，供 GDS 演示。"""
    if _driver is None:
        raise HTTPException(status_code=503, detail="Neo4j driver not initialized")
    with _driver.session() as session:
        session.run("MATCH (n) DETACH DELETE n")
        session.run(
            """
            CREATE (a:Person {name: 'A'}), (b:Person {name: 'B'}), (c:Person {name: 'C'}), (d:Person {name: 'D'})
            CREATE (a)-[:KNOWS]->(b), (b)-[:KNOWS]->(c), (a)-[:KNOWS]->(c), (c)-[:KNOWS]->(d)
            """
        )
    return {"ok": True, "message": "Seeded Person/KNOWS graph"}


@app.post("/v1/demo/gds-pagerank")
def demo_gds_pagerank():
    """投影内存图并运行 gds.pageRank.stream，验证 GDS 是否可用。"""
    if _driver is None:
        raise HTTPException(status_code=503, detail="Neo4j driver not initialized")
    graph_name = "demoGraph"
    with _driver.session() as session:
        names = session.run("CALL gds.graph.list() YIELD graphName RETURN collect(graphName) AS names").single()
        if names and graph_name in (names.get("names") or []):
            session.run("CALL gds.graph.drop($name)", {"name": graph_name})
        session.run(
            "CALL gds.graph.project($name, 'Person', 'KNOWS') YIELD graphName RETURN graphName",
            {"name": graph_name},
        )
        rows = session.run(
            """
            CALL gds.pageRank.stream($name)
            YIELD nodeId, score
            RETURN gds.util.asNode(nodeId).name AS name, score
            ORDER BY score DESC
            """,
            {"name": graph_name},
        )
        records = _records_to_list(rows)
    return {"graph": graph_name, "pageRank": records}


@app.get("/v1/gds/catalog")
def gds_catalog(category: str | None = None):
    """返回 `docs/algorithms/gds_catalog.json` 中的算法清单（含适用场景与官方文档链接）。"""
    rows = list(_load_gds_catalog())
    if not rows:
        raise HTTPException(
            status_code=503,
            detail="GDS catalog file missing; run python scripts/export_gds_algorithm_catalog.py",
        )
    if category:
        rows = [r for r in rows if r.get("category") == category]
    return {"count": len(rows), "algorithms": rows}


@app.get("/v1/gds/catalog/{algorithm_id}")
def gds_catalog_item(algorithm_id: str):
    for row in _load_gds_catalog():
        if row.get("id") == algorithm_id:
            return row
    raise HTTPException(status_code=404, detail="Unknown algorithm id")


@app.get("/")
def root():
    rows = [row for row in _load_gds_catalog() if row.get("id")]
    exp = [f"POST /v1/gds/{r.get('category')}/{r.get('id')}" for r in rows[:8]]
    if len(rows) > 8:
        exp.append(f"... 共 {len(rows)} 个算法体验路由（按 category 分组），见 OpenAPI /docs")
    return {
        "service": "neo4j-reasoning-api",
        "docs": "/docs",
        "endpoints": [
            "/health",
            "/v1/cypher",
            "/v1/demo/seed",
            "/v1/demo/gds-pagerank",
            "/v1/gds/catalog",
            "/v1/gds/catalog/{algorithm_id}",
            *exp,
        ],
        "neo4j_browser": "http://localhost:7474",
    }
