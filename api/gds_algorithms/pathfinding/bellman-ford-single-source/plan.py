"""GDS 体验计划：bellman-ford-single-source（大类 pathfinding）。可单独修改本文件解耦其它算法。"""
from __future__ import annotations

from gds_experience_types import ExperiencePlan

ALGORITHM_ID = 'bellman-ford-single-source'
CATEGORY = 'pathfinding'

PLAN = ExperiencePlan(
    seed="\nMATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n\nCREATE\n  (s:GdsExperience {demo: $demo, name: 'S'}),\n  (x:GdsExperience {demo: $demo, name: 'X'}),\n  (y:GdsExperience {demo: $demo, name: 'Y'}),\n  (t:GdsExperience {demo: $demo, name: 'T'})\nCREATE (s)-[:GDS_BF {weight: 1.0}]->(x),\n       (x)-[:GDS_BF {weight: -2.0}]->(y),\n       (y)-[:GDS_BF {weight: 1.0}]->(t),\n       (s)-[:GDS_BF {weight: 4.0}]->(t)\n",
    project="\nCALL gds.graph.project(\n  $g,\n  'GdsExperience',\n  { GDS_BF: { type: 'GDS_BF', orientation: 'NATURAL', properties: ['weight'] } }\n) YIELD graphName RETURN graphName\n",
    pre=(),
    main="\nMATCH (s:GdsExperience {demo: $demo, name: 'S'})\nCALL gds.bellmanFord.stream($g, { sourceNode: s, relationshipWeightProperty: 'weight' })\nYIELD index, sourceNode, targetNode, totalCost, nodeIds, costs\nRETURN index,\n       gds.util.asNode(sourceNode).name AS sourceName,\n       gds.util.asNode(targetNode).name AS targetName,\n       totalCost,\n       [nid IN nodeIds | gds.util.asNode(nid).name] AS names,\n       costs\nORDER BY index\n",
    mode='default',
    info=None,
)
