"""GDS 体验计划：prize-collecting-steiner-tree（大类 pathfinding）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'prize-collecting-steiner-tree'
CATEGORY = 'pathfinding'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (a:GdsExperience {demo: $demo, name: 'A', prize: 5.0}),\n  (b:GdsExperience {demo: $demo, name: 'B', prize: 20.0}),\n  (c:GdsExperience {demo: $demo, name: 'C', prize: 11.0}),\n  (d:GdsExperience {demo: $demo, name: 'D', prize: 10.0})\nCREATE (a)-[:GDS_EXP {w: 1.0, cost: 10.0, capacity: 10.0}]->(b),\n       (b)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(c),\n       (a)-[:GDS_EXP {w: 1.0, cost: 7.0, capacity: 10.0}]->(c),\n       (c)-[:GDS_EXP {w: 1.0, cost: 4.0, capacity: 10.0}]->(d)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_EXP: { type: 'GDS_EXP', orientation: 'UNDIRECTED', properties: ['w', 'cost', 'capacity'] } },\n  { nodeProperties: ['coordinates', 'lat', 'lon', 'prize', 'community'] }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main="\nCALL gds.prizeSteinerTree.stream($g, {\n  relationshipWeightProperty: 'cost',\n  prizeProperty: 'prize'\n})\nYIELD nodeId, parentId, weight\nRETURN gds.util.asNode(nodeId).name AS node, gds.util.asNode(parentId).name AS parent, weight\nORDER BY node\n",
    mode='default',
    info=None,
)
