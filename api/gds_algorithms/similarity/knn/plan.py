"""GDS 体验计划：knn（大类 similarity）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'knn'
CATEGORY = 'similarity'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (a:GdsExperience {demo: $demo, name: 'A', lat: 0.0, lon: 0.0, community: 0, coordinates: [0.0, 0.0], prize: 1.0}),\n  (b:GdsExperience {demo: $demo, name: 'B', lat: 1.0, lon: 2.0, community: 0, coordinates: [2.0, 1.0], prize: 2.0}),\n  (c:GdsExperience {demo: $demo, name: 'C', lat: 2.0, lon: 1.0, community: 0, coordinates: [1.0, 2.0], prize: 4.0}),\n  (d:GdsExperience {demo: $demo, name: 'D', lat: 3.0, lon: 3.0, community: 1, coordinates: [5.0, 1.0], prize: 3.0}),\n  (e:GdsExperience {demo: $demo, name: 'E', lat: 4.0, lon: 0.0, community: 1, coordinates: [10.0, 2.0], prize: 2.0})\nCREATE (a)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(b),\n       (b)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(c),\n       (a)-[:GDS_EXP {w: 1.0, cost: 4.0, capacity: 10.0}]->(c),\n       (c)-[:GDS_EXP {w: 1.0, cost: 2.0, capacity: 10.0}]->(d),\n       (d)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(e)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_EXP: { type: 'GDS_EXP', orientation: 'UNDIRECTED', properties: ['w', 'cost', 'capacity'] } },\n  { nodeProperties: ['coordinates', 'lat', 'lon', 'prize', 'community'] }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main="\nCALL gds.knn.stream($g, {\n  topK: 2,\n  nodeProperties: ['coordinates'],\n  randomSeed: 42,\n  concurrency: 1,\n  sampleRate: 1.0,\n  deltaThreshold: 0.0\n})\nYIELD node1, node2, similarity\nRETURN gds.util.asNode(node1).name AS n1, gds.util.asNode(node2).name AS n2, similarity\nORDER BY n1, similarity DESC\n",
    mode='default',
    info=None,
)
