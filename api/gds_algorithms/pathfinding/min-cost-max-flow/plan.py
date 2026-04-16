"""GDS 体验计划：min-cost-max-flow（大类 pathfinding）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'min-cost-max-flow'
CATEGORY = 'pathfinding'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (a:GdsExperience {demo: $demo, name: 'A'}),\n  (b:GdsExperience {demo: $demo, name: 'B'}),\n  (c:GdsExperience {demo: $demo, name: 'C'}),\n  (d:GdsExperience {demo: $demo, name: 'D'}),\n  (e:GdsExperience {demo: $demo, name: 'E'}),\n  (f:GdsExperience {demo: $demo, name: 'F'})\nCREATE (a)-[:GDS_EXP {capacity: 4.0, cost: 50.0, w: 1.0}]->(b),\n       (a)-[:GDS_EXP {capacity: 6.0, cost: 100.0, w: 1.0}]->(c),\n       (b)-[:GDS_EXP {capacity: 7.0, cost: 100.0, w: 1.0}]->(d),\n       (c)-[:GDS_EXP {capacity: 2.0, cost: 200.0, w: 1.0}]->(d),\n       (b)-[:GDS_EXP {capacity: 5.0, cost: 150.0, w: 1.0}]->(e),\n       (d)-[:GDS_EXP {capacity: 5.0, cost: 300.0, w: 1.0}]->(e),\n       (f)-[:GDS_EXP {capacity: 3.0, cost: 100.0, w: 1.0}]->(d)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_EXP: { type: 'GDS_EXP', orientation: 'NATURAL', properties: ['w', 'cost', 'capacity'] } }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main="\nMATCH (a:GdsExperience {demo: $demo, name: 'A'}), (e:GdsExperience {demo: $demo, name: 'E'})\nCALL gds.maxFlow.minCost.stream($g, {\n  sourceNodes: [a],\n  targetNodes: [e],\n  capacityProperty: 'capacity',\n  costProperty: 'cost'\n})\nYIELD source, target, flow\nRETURN gds.util.asNode(source).name AS src, gds.util.asNode(target).name AS tgt, flow\nORDER BY src, tgt\n",
    mode='default',
    info=None,
)
