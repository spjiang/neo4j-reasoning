"""GDS 体验计划：filtered-node-similarity（大类 similarity）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'filtered-node-similarity'
CATEGORY = 'similarity'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (a:GdsExperience:ExpLeft {demo: $demo, name: 'LA', age: 22.0, coordinates: [1.0, 0.0]}),\n  (b:GdsExperience:ExpLeft {demo: $demo, name: 'LB', age: 24.0, coordinates: [1.1, 0.1]}),\n  (x:GdsExperience:ExpRight {demo: $demo, name: 'RX', age: 40.0, coordinates: [9.0, 9.0]}),\n  (y:GdsExperience:ExpRight {demo: $demo, name: 'RY', age: 41.0, coordinates: [9.2, 8.8]})\nCREATE (a)-[:GDS_SIM {w: 1.0}]->(x), (b)-[:GDS_SIM {w: 1.0}]->(x), (a)-[:GDS_SIM {w: 1.0}]->(y)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_SIM: { type: 'GDS_SIM', orientation: 'UNDIRECTED', properties: ['w'] } },\n  { nodeProperties: ['age', 'coordinates'] }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main="\nCALL gds.nodeSimilarity.filtered.stream($g, {\n  sourceNodeFilter: 'ExpLeft',\n  targetNodeFilter: 'ExpRight',\n  topK: 2,\n  similarityCutoff: 0.0\n})\nYIELD node1, node2, similarity\nRETURN gds.util.asNode(node1).name AS n1, gds.util.asNode(node2).name AS n2, similarity\nORDER BY n1, n2\n",
    mode='default',
    info=None,
)
