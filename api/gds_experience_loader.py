"""从 api/gds_algorithms/<category>/<algorithm_id>/plan.py 加载各算法体验计划。"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path
from typing import Any

from gds_experience_types import ExperiencePlan


def algorithms_package_root() -> Path:
    return Path(__file__).resolve().parent / "gds_algorithms"


def load_experience_registry(
    base: Path | None = None,
    *,
    catalog_id_to_category: dict[str, str] | None = None,
) -> dict[str, ExperiencePlan]:
    """扫描 ``gds_algorithms`` 目录，加载每个 ``plan.py`` 中的 ``PLAN``。"""
    root = base or algorithms_package_root()
    if not root.is_dir():
        return {}

    registry: dict[str, ExperiencePlan] = {}
    for category_dir in sorted(root.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith((".", "_")):
            continue
        cat = category_dir.name
        if not re.fullmatch(r"[a-z0-9-]+", cat):
            raise ValueError(f"非法大类目录名: {cat!r}")
        for algo_dir in sorted(category_dir.iterdir()):
            if not algo_dir.is_dir():
                continue
            plan_py = algo_dir / "plan.py"
            if not plan_py.is_file():
                continue
            algo_id = algo_dir.name
            mod_name = f"gds_algo__{cat}__{algo_id}".replace("-", "_")
            spec = importlib.util.spec_from_file_location(mod_name, plan_py)
            if spec is None or spec.loader is None:
                raise RuntimeError(f"无法加载 {plan_py}")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if not hasattr(module, "PLAN"):
                raise RuntimeError(f"{plan_py} 缺少 PLAN")
            plan: ExperiencePlan = module.PLAN
            declared = getattr(module, "ALGORITHM_ID", None)
            if declared is not None and declared != algo_id:
                raise RuntimeError(f"{plan_py} ALGORITHM_ID={declared!r} 与目录名 {algo_id!r} 不一致")
            declared_cat = getattr(module, "CATEGORY", None)
            if declared_cat is not None and declared_cat != cat:
                raise RuntimeError(f"{plan_py} CATEGORY={declared_cat!r} 与父目录 {cat!r} 不一致")
            if catalog_id_to_category is not None:
                expected = catalog_id_to_category.get(algo_id)
                if expected and expected != cat:
                    raise RuntimeError(
                        f"算法 {algo_id!r} 在 catalog 中 category={expected!r}，与路径 {cat!r} 不一致"
                    )
            registry[algo_id] = plan
    return registry
