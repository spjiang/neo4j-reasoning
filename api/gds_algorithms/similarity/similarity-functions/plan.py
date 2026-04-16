"""GDS 体验计划：similarity-functions（大类 similarity）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'similarity-functions'
CATEGORY = 'similarity'

PLAN = ExperiencePlan(
    seed='',
    project=None,
    pre=(),
    main='\nRETURN\n  gds.similarity.cosine([1.0, 5.0, 3.0, 6.7], [5.0, 2.5, 3.1, 9.0]) AS cosine,\n  gds.similarity.jaccard([1.0, 5.0, 3.0, 6.7], [5.0, 2.5, 3.1, 9.0]) AS jaccard,\n  gds.similarity.pearson([1.0, 5.0, 3.0, 6.7], [5.0, 2.5, 3.1, 9.0]) AS pearson,\n  gds.similarity.euclideanDistance([1.0, 5.0, 3.0, 6.7], [5.0, 2.5, 3.1, 9.0]) AS euclideanDistance\n',
    mode='cypher_only',
    info=None,
)
