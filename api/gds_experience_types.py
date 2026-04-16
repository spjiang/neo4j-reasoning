"""GDS 单算法体验计划的数据结构（供 gds_algorithms 下各 plan.py 引用）。"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ExperiencePlan:
    seed: str
    project: str | None
    pre: tuple[str, ...] = ()
    main: str = ""
    mode: str = "default"
    info: dict[str, Any] | None = None
