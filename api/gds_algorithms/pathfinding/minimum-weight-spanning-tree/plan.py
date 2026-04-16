"""GDS 体验计划：minimum-weight-spanning-tree（大类 pathfinding）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'minimum-weight-spanning-tree'
CATEGORY = 'pathfinding'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (a:GdsExperience {demo: $demo, name: 'A'}),\n  (b:GdsExperience {demo: $demo, name: 'B'}),\n  (c:GdsExperience {demo: $demo, name: 'C'}),\n  (d:GdsExperience {demo: $demo, name: 'D'}),\n  (e:GdsExperience {demo: $demo, name: 'E'})\nCREATE (a)-[:GDS_EXP {w: 1.0, cost: 2.0, capacity: 10.0}]->(b),\n       (b)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(c),\n       (b)-[:GDS_EXP {w: 1.0, cost: 4.0, capacity: 10.0}]->(d),\n       (c)-[:GDS_EXP {w: 1.0, cost: 3.0, capacity: 10.0}]->(e)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_EXP: { type: 'GDS_EXP', orientation: 'UNDIRECTED', properties: ['w', 'cost', 'capacity'] } },\n  { nodeProperties: ['coordinates', 'lat', 'lon', 'prize', 'community'] }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main="\nMATCH (s:GdsExperience {demo: $demo, name: 'A'})\nCALL gds.spanningTree.stream($g, {\n  sourceNode: id(s),\n  relationshipWeightProperty: 'cost'\n})\nYIELD nodeId, parentId, weight\nRETURN gds.util.asNode(nodeId).name AS node, gds.util.asNode(parentId).name AS parent, weight\nORDER BY node\n",
    mode='default',
    info=None,
)
