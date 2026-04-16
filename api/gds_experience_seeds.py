"""共享 Cypher 片段：演示图种子与投影（各算法 plan.py 可引用以减少重复）。"""

from __future__ import annotations

# --- 通用小图：无向 GDS_EXP，含 w/cost/capacity 与 coordinates（部分算法复用）---
SEED_UNDIRECTED_SOCIAL = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (a:GdsExperience {demo: $demo, name: 'A', lat: 0.0, lon: 0.0, community: 0, coordinates: [0.0, 0.0], prize: 1.0}),
  (b:GdsExperience {demo: $demo, name: 'B', lat: 1.0, lon: 2.0, community: 0, coordinates: [2.0, 1.0], prize: 2.0}),
  (c:GdsExperience {demo: $demo, name: 'C', lat: 2.0, lon: 1.0, community: 0, coordinates: [1.0, 2.0], prize: 4.0}),
  (d:GdsExperience {demo: $demo, name: 'D', lat: 3.0, lon: 3.0, community: 1, coordinates: [5.0, 1.0], prize: 3.0}),
  (e:GdsExperience {demo: $demo, name: 'E', lat: 4.0, lon: 0.0, community: 1, coordinates: [10.0, 2.0], prize: 2.0})
CREATE (a)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(b),
       (b)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(c),
       (a)-[:GDS_EXP {w: 1.0, cost: 4.0, capacity: 10.0}]->(c),
       (c)-[:GDS_EXP {w: 1.0, cost: 2.0, capacity: 10.0}]->(d),
       (d)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(e)
"""

PROJ_UNDIRECTED_WEIGHTED = """
CALL gds.graph.project(
  $g,
  'GdsExperience',
  { GDS_EXP: { type: 'GDS_EXP', orientation: 'UNDIRECTED', properties: ['w', 'cost', 'capacity'] } },
  { nodeProperties: ['coordinates', 'lat', 'lon', 'prize', 'community'] }
) YIELD graphName RETURN graphName
"""

PROJ_UNDIRECTED_SIMPLE = """
CALL gds.graph.project(
  $g,
  'GdsExperience',
  { GDS_EXP: { type: 'GDS_EXP', orientation: 'UNDIRECTED', properties: ['w', 'cost', 'capacity'] } }
) YIELD graphName RETURN graphName
"""

SEED_DIRECTED_CYCLE = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (a:GdsExperience {demo: $demo, name: 'A'}),
  (b:GdsExperience {demo: $demo, name: 'B'}),
  (c:GdsExperience {demo: $demo, name: 'C'}),
  (d:GdsExperience {demo: $demo, name: 'D'})
CREATE (a)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(b),
       (b)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(c),
       (c)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(a),
       (c)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(d)
"""

PROJ_DIRECTED = """
CALL gds.graph.project(
  $g,
  'GdsExperience',
  { GDS_DIR: { type: 'GDS_DIR', orientation: 'NATURAL', properties: ['w', 'cost', 'capacity'] } }
) YIELD graphName RETURN graphName
"""

SEED_DAG_CHAIN = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (t0:GdsExperience {demo: $demo, name: 'T0'}),
  (t1:GdsExperience {demo: $demo, name: 'T1'}),
  (t2:GdsExperience {demo: $demo, name: 'T2'}),
  (t3:GdsExperience {demo: $demo, name: 'T3'})
CREATE (t0)-[:GDS_DAG {w: 1.0, cost: 2.0}]->(t1),
       (t1)-[:GDS_DAG {w: 1.0, cost: 1.0}]->(t2),
       (t0)-[:GDS_DAG {w: 1.0, cost: 1.0}]->(t2),
       (t2)-[:GDS_DAG {w: 1.0, cost: 3.0}]->(t3)
"""

PROJ_DAG = """
CALL gds.graph.project(
  $g,
  'GdsExperience',
  { GDS_DAG: { type: 'GDS_DAG', orientation: 'NATURAL', properties: ['w', 'cost'] } }
) YIELD graphName RETURN graphName
"""

SEED_FLOW = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (a:GdsExperience {demo: $demo, name: 'A'}),
  (b:GdsExperience {demo: $demo, name: 'B'}),
  (c:GdsExperience {demo: $demo, name: 'C'}),
  (d:GdsExperience {demo: $demo, name: 'D'}),
  (e:GdsExperience {demo: $demo, name: 'E'}),
  (f:GdsExperience {demo: $demo, name: 'F'})
CREATE (a)-[:GDS_EXP {capacity: 4.0, cost: 50.0, w: 1.0}]->(b),
       (a)-[:GDS_EXP {capacity: 6.0, cost: 100.0, w: 1.0}]->(c),
       (b)-[:GDS_EXP {capacity: 7.0, cost: 100.0, w: 1.0}]->(d),
       (c)-[:GDS_EXP {capacity: 2.0, cost: 200.0, w: 1.0}]->(d),
       (b)-[:GDS_EXP {capacity: 5.0, cost: 150.0, w: 1.0}]->(e),
       (d)-[:GDS_EXP {capacity: 5.0, cost: 300.0, w: 1.0}]->(e),
       (f)-[:GDS_EXP {capacity: 3.0, cost: 100.0, w: 1.0}]->(d)
"""

PROJ_FLOW_DIRECTED = """
CALL gds.graph.project(
  $g,
  'GdsExperience',
  { GDS_EXP: { type: 'GDS_EXP', orientation: 'NATURAL', properties: ['w', 'cost', 'capacity'] } }
) YIELD graphName RETURN graphName
"""

SEED_BELLMAN = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (s:GdsExperience {demo: $demo, name: 'S'}),
  (x:GdsExperience {demo: $demo, name: 'X'}),
  (y:GdsExperience {demo: $demo, name: 'Y'}),
  (t:GdsExperience {demo: $demo, name: 'T'})
CREATE (s)-[:GDS_BF {weight: 1.0}]->(x),
       (x)-[:GDS_BF {weight: -2.0}]->(y),
       (y)-[:GDS_BF {weight: 1.0}]->(t),
       (s)-[:GDS_BF {weight: 4.0}]->(t)
"""

PROJ_BELLMAN = """
CALL gds.graph.project(
  $g,
  'GdsExperience',
  { GDS_BF: { type: 'GDS_BF', orientation: 'NATURAL', properties: ['weight'] } }
) YIELD graphName RETURN graphName
"""

SEED_STEINER = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (a:GdsExperience {demo: $demo, name: 'A'}),
  (b:GdsExperience {demo: $demo, name: 'B'}),
  (c:GdsExperience {demo: $demo, name: 'C'}),
  (d:GdsExperience {demo: $demo, name: 'D'})
CREATE (a)-[:GDS_EXP {w: 1.0, cost: 3.0, capacity: 10.0}]->(b),
       (b)-[:GDS_EXP {w: 1.0, cost: 2.0, capacity: 10.0}]->(c),
       (a)-[:GDS_EXP {w: 1.0, cost: 5.0, capacity: 10.0}]->(c),
       (c)-[:GDS_EXP {w: 1.0, cost: 4.0, capacity: 10.0}]->(d)
"""

SEED_PRIZE = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (a:GdsExperience {demo: $demo, name: 'A', prize: 5.0}),
  (b:GdsExperience {demo: $demo, name: 'B', prize: 20.0}),
  (c:GdsExperience {demo: $demo, name: 'C', prize: 11.0}),
  (d:GdsExperience {demo: $demo, name: 'D', prize: 10.0})
CREATE (a)-[:GDS_EXP {w: 1.0, cost: 10.0, capacity: 10.0}]->(b),
       (b)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(c),
       (a)-[:GDS_EXP {w: 1.0, cost: 7.0, capacity: 10.0}]->(c),
       (c)-[:GDS_EXP {w: 1.0, cost: 4.0, capacity: 10.0}]->(d)
"""

SEED_KSPAN = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (a:GdsExperience {demo: $demo, name: 'A'}),
  (b:GdsExperience {demo: $demo, name: 'B'}),
  (c:GdsExperience {demo: $demo, name: 'C'}),
  (d:GdsExperience {demo: $demo, name: 'D'}),
  (e:GdsExperience {demo: $demo, name: 'E'})
CREATE (a)-[:GDS_EXP {w: 1.0, cost: 2.0, capacity: 10.0}]->(b),
       (b)-[:GDS_EXP {w: 1.0, cost: 1.0, capacity: 10.0}]->(c),
       (b)-[:GDS_EXP {w: 1.0, cost: 4.0, capacity: 10.0}]->(d),
       (c)-[:GDS_EXP {w: 1.0, cost: 3.0, capacity: 10.0}]->(e)
"""

SEED_CELF = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (a:GdsExperience {demo: $demo, name: 'A'}),
  (b:GdsExperience {demo: $demo, name: 'B'}),
  (c:GdsExperience {demo: $demo, name: 'C'}),
  (d:GdsExperience {demo: $demo, name: 'D'}),
  (e:GdsExperience {demo: $demo, name: 'E'})
CREATE (a)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(b),
       (b)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(c),
       (a)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(c),
       (c)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(d),
       (d)-[:GDS_DIR {w: 1.0, cost: 1.0, capacity: 5.0}]->(e)
"""

SEED_LINK = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (p:GdsExperience {demo: $demo, name: 'P'}),
  (q:GdsExperience {demo: $demo, name: 'Q'}),
  (r:GdsExperience {demo: $demo, name: 'R', community: 1}),
  (s:GdsExperience {demo: $demo, name: 'S', community: 1}),
  (t:GdsExperience {demo: $demo, name: 'T', community: 2})
CREATE (p)-[:GDS_EXP]->(r), (p)-[:GDS_EXP]->(s), (q)-[:GDS_EXP]->(r), (q)-[:GDS_EXP]->(s), (r)-[:GDS_EXP]->(s)
"""

SEED_FILTERED = """
MATCH (n:GdsExperience {demo: $demo}) DETACH DELETE n
CREATE
  (a:GdsExperience:ExpLeft {demo: $demo, name: 'LA', age: 22.0, coordinates: [1.0, 0.0]}),
  (b:GdsExperience:ExpLeft {demo: $demo, name: 'LB', age: 24.0, coordinates: [1.1, 0.1]}),
  (x:GdsExperience:ExpRight {demo: $demo, name: 'RX', age: 40.0, coordinates: [9.0, 9.0]}),
  (y:GdsExperience:ExpRight {demo: $demo, name: 'RY', age: 41.0, coordinates: [9.2, 8.8]})
CREATE (a)-[:GDS_SIM {w: 1.0}]->(x), (b)-[:GDS_SIM {w: 1.0}]->(x), (a)-[:GDS_SIM {w: 1.0}]->(y)
"""

PROJ_FILTERED = """
CALL gds.graph.project(
  $g,
  'GdsExperience',
  { GDS_SIM: { type: 'GDS_SIM', orientation: 'UNDIRECTED', properties: ['w'] } },
  { nodeProperties: ['age', 'coordinates'] }
) YIELD graphName RETURN graphName
"""


def louvain_mutate_pre() -> str:
    return """
CALL gds.louvain.mutate($g, { mutateProperty: 'community', relationshipWeightProperty: 'w' })
YIELD communityCount RETURN communityCount
"""


PRE_LOUVAIN_COMMUNITY_METRICS = (louvain_mutate_pre(),)
