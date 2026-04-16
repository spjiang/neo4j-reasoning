"""GDS 体验计划：topological-sort（大类 dag）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'topological-sort'
CATEGORY = 'dag'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (t0:GdsExperience {demo: $demo, name: 'T0'}),\n  (t1:GdsExperience {demo: $demo, name: 'T1'}),\n  (t2:GdsExperience {demo: $demo, name: 'T2'}),\n  (t3:GdsExperience {demo: $demo, name: 'T3'})\nCREATE (t0)-[:GDS_DAG {w: 1.0, cost: 2.0}]->(t1),\n       (t1)-[:GDS_DAG {w: 1.0, cost: 1.0}]->(t2),\n       (t0)-[:GDS_DAG {w: 1.0, cost: 1.0}]->(t2),\n       (t2)-[:GDS_DAG {w: 1.0, cost: 3.0}]->(t3)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_DAG: { type: 'GDS_DAG', orientation: 'NATURAL', properties: ['w', 'cost'] } }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main='\nCALL gds.dag.topologicalSort.stream($g, { computeMaxDistanceFromSource: true })\nYIELD nodeId, maxDistanceFromSource\nRETURN gds.util.asNode(nodeId).name AS name, maxDistanceFromSource\nORDER BY maxDistanceFromSource, name\n',
    mode='default',
    info=None,
)
