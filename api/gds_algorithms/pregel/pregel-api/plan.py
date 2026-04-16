"""GDS 体验计划：pregel-api（大类 pregel）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'pregel-api'
CATEGORY = 'pregel'

PLAN = ExperiencePlan(
    seed='',
    project=None,
    pre=(),
    main='',
    mode='info_only',
    info={'message_zh': 'Pregel API 用于在 GDS 中用 Java 扩展自定义顶点计算；无单条 Cypher 可「一键运行」。请参考官方文档中的 Java 示例与部署方式。', 'official': 'https://neo4j.com/docs/graph-data-science/current/algorithms/pregel-api/'},
)
