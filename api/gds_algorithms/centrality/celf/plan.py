"""GDS 体验计划：celf（大类 centrality）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'celf'
CATEGORY = 'centrality'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (a:GdsExperience {demo: $demo, name: 'A'}),\n  (b:GdsExperience {demo: $demo, name: 'B'}),\n  (c:GdsExperience {demo: $demo, name: 'C'}),\n  (d:GdsExperience {demo: $demo, name: 'D'}),\n  (e:GdsExperience {demo: $demo, name: 'E'})\nCREATE (a)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(b),\n       (b)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(c),\n       (a)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(c),\n       (c)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(d),\n       (d)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(e)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_DIR: { type: 'GDS_DIR', orientation: 'NATURAL', properties: ['w', 'cost', 'capacity'] } }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main='\nCALL gds.influenceMaximization.celf.stream($g, { seedSetSize: 2 })\nYIELD nodeId, spread\nRETURN gds.util.asNode(nodeId).name AS name, spread ORDER BY spread DESC\n',
    mode='default',
    info=None,
)
