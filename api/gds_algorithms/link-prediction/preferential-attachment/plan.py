"""GDS 体验计划：preferential-attachment（大类 link-prediction）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'preferential-attachment'
CATEGORY = 'link-prediction'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (p:GdsExperience {demo: $demo, name: 'P'}),\n  (q:GdsExperience {demo: $demo, name: 'Q'}),\n  (r:GdsExperience {demo: $demo, name: 'R', community: 1}),\n  (s:GdsExperience {demo: $demo, name: 'S', community: 1}),\n  (t:GdsExperience {demo: $demo, name: 'T', community: 2})\nCREATE (p)-[:GDS_EXP]->(r), (p)-[:GDS_EXP]->(s), (q)-[:GDS_EXP]->(r), (q)-[:GDS_EXP]->(s), (r)-[:GDS_EXP]->(s)\n",
    project=None,
    pre=(),
    main="\nMATCH (p:GdsExperience {demo: $demo, name: 'P'}), (q:GdsExperience {demo: $demo, name: 'Q'})\nRETURN gds.linkprediction.preferentialAttachment(p, q, {relationshipQuery: 'GDS_EXP'}) AS score\n",
    mode='cypher_only',
    info=None,
)
