"""GDS 体验计划：delta-single-source（大类 pathfinding）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'delta-single-source'
CATEGORY = 'pathfinding'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (a:GdsExperience {demo: $demo, name: 'A', lat: 0.0, lon: 0.0, community: 0, coordinates: [0.0, 0.0], prize: 1.0}),\n  (b:GdsExperience {demo: $demo, name: 'B', lat: 1.0, lon: 2.0, community: 0, coordinates: [2.0, 1.0], prize: 2.0}),\n  (c:GdsExperience {demo: $demo, name: 'C', lat: 2.0, lon: 1.0, community: 0, coordinates: [1.0, 2.0], prize: 4.0}),\n  (d:GdsExperience {demo: $demo, name: 'D', lat: 3.0, lon: 3.0, community: 1, coordinates: [5.0, 1.0], prize: 3.0}),\n  (e:GdsExperience {demo: $demo, name: 'E', lat: 4.0, lon: 0.0, community: 1, coordinates: [10.0, 2.0], prize: 2.0})\nCREATE (a)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(b),\n       (b)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(c),\n       (a)-[:GDS_EXP {w: 1.0, cost: 4.0, capacity: 10.0}]->(c),\n       (c)-[:GDS_EXP {w: 1.0, cost: 2.0, capacity: 10.0}]->(d),\n       (d)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(e)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_EXP: { type: 'GDS_EXP', orientation: 'UNDIRECTED', properties: ['w', 'cost', 'capacity'] } },\n  { nodeProperties: ['coordinates', 'lat', 'lon', 'prize', 'community'] }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main="\nMATCH (s:GdsExperience {demo: $demo, name: 'A'})\nCALL gds.allShortestPaths.delta.stream($g, {\n  sourceNode: id(s),\n  relationshipWeightProperty: 'cost',\n  delta: 3.0\n})\nYIELD index, sourceNode, targetNode, totalCost, nodeIds\nRETURN index,\n       gds.util.asNode(sourceNode).name AS sourceName,\n       gds.util.asNode(targetNode).name AS targetName,\n       totalCost,\n       [nid IN nodeIds | gds.util.asNode(nid).name] AS nodeNames\nORDER BY index\nLIMIT 30\n",
    mode='default',
    info=None,
)
