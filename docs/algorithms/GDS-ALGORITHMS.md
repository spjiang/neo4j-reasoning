# Neo4j GDS 算法与适用场景

本页由 `scripts/export_gds_algorithm_catalog.py` 根据官方算法索引整理，侧重**何时选用**；具体语法、执行模式与配置以官方手册为准。

- 官方算法总览：[Graph algorithms](https://neo4j.com/docs/graph-data-science/current/algorithms/)
- 机器可读清单：同目录下的 `gds_catalog.json`（供 FastAPI `/v1/gds/catalog` 使用）

> 说明：GDS 中算法以 `CALL gds.*` 等形式运行，通常需先 `gds.graph.project`（或 Cypher projection）将图载入内存目录；本仓库的 `POST /v1/cypher` 与演示接口用于本地验证。

## 1.中心性(Centrality)

### 文章排名（Article Rank）

- **id**: `article-rank`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/article-rank/
- **适用场景**: 引文/推荐类网络中衡量节点影响力的 PageRank 变体；边权重越大的邻居对得分贡献越大。适合论文引用、内容传播权重不均的场景。

### 割点（Articulation Points）

- **id**: `articulation-points`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/articulation-points/
- **适用场景**: 找出删除后会增加连通分量的关键节点；用于网络韧性、单点故障识别、关键基础设施保护。

### 介数中心性（Betweenness Centrality）

- **id**: `betweenness-centrality`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/betweenness-centrality/
- **适用场景**: 衡量节点在最短路径上的“桥梁”程度；适合路由/物流枢纽发现、信息中介识别、供应链瓶颈分析。

### 桥边（Bridges）

- **id**: `bridges`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/bridges/
- **适用场景**: 找出删除后会分裂图的关键边；用于通信骨干单链路风险、关键依赖关系审计。

### CELF 影响力最大化（CELF）

- **id**: `celf`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/celf/
- **适用场景**: 在独立级联等传播模型下近似选择 k 个种子节点以最大化影响范围；适合营销投放、谣言干预点选取。

### 紧密中心性（Closeness Centrality）

- **id**: `closeness-centrality`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/closeness-centrality/
- **适用场景**: 节点到其余节点平均距离的倒数；适合设施选址（急救站、数据中心）、平均可达性评估。

### 度中心性（Degree Centrality）

- **id**: `degree-centrality`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/degree-centrality/
- **适用场景**: 按度数衡量直接连接规模；适合快速筛查超级节点、冷启动热门检测。

### 特征向量中心性（Eigenvector Centrality）

- **id**: `eigenvector-centrality`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/eigenvector-centrality/
- **适用场景**: 邻居重要性递归加权；适合“被重要节点指向”的声望模型（学术合作、社交精英圈）。

### PageRank（PageRank）

- **id**: `page-rank`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/page-rank/
- **适用场景**: 经典链接分析，衡量随机游走下的稳态访问概率；适合网页排序、引用网络、推荐系统基础特征。

### 谐波中心性（Harmonic Centrality）

- **id**: `harmonic-centrality`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/harmonic-centrality/
- **适用场景**: 紧密中心性的变体，对不连通图更稳健（不可达距离按 0 处理）；适合城市服务覆盖、断连网络可达性。

### HITS（HITS）

- **id**: `hits`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/hits/
- **适用场景**: 同时给出 Hub 与 Authority 分数；适合有向超链接网络的主题发现与双向重要性刻画。

## 2.社区检测(Community Detection)

### 团计数（Clique Counting）

- **id**: `clique-counting`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/clique-counting/
- **适用场景**: 统计节点参与的 k-团数量（≥3）；适合密集社交核、协同团伙、拓扑聚簇强度分析。

### 导纳度量（Conductance metric）

- **id**: `conductance`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/conductance/
- **适用场景**: 评估给定社区划分的边界稀疏程度；常与 Louvain/Leiden 联用作社区质量打分与对比。

### HDBSCAN（HDBSCAN）

- **id**: `hdbscan`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/hdbscan/
- **适用场景**: 基于节点属性向量做密度聚类；适合属性+结构混合的客群/异常簇发现（需向量特征）。

### K 核分解（K-Core Decomposition）

- **id**: `k-core`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/k-core/
- **适用场景**: 按最小度阈值层层剥离；适合发现坚韧子图、游戏公会核心、学术合作硬核圈。

### K-1 着色（K-1 Coloring）

- **id**: `k1coloring`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/k1coloring/
- **适用场景**: 快速近似图着色用于并行调度、资源冲突拆分；适合任务分配、频谱/时隙规划近似解。

### K 均值聚类（K-Means Clustering）

- **id**: `kmeans`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/kmeans/
- **适用场景**: 仅用节点属性向量聚类（忽略边）；适合属性驱动的市场分群、与图算法结果后处理组合。

### 标签传播（Label Propagation）

- **id**: `label-propagation`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/label-propagation/
- **适用场景**: 极快的社区发现，适合超大规模初筛、实时社区漂移监测、弱监督社区初始化。

### Leiden（Leiden）

- **id**: `leiden`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/leiden/
- **适用场景**: Louvain 改进，社区划分更稳定；适合高质量模块度优化、需要可重复社区边界的分析。

### 局部聚类系数（Local Clustering Coefficient）

- **id**: `local-clustering-coefficient`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/local-clustering-coefficient/
- **适用场景**: 衡量节点邻域三角闭合程度；适合好友圈紧密程度、欺诈环局部密度信号。

### Louvain（Louvain）

- **id**: `louvain`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/louvain/
- **适用场景**: 经典模块度优化社区发现；适合通用网络社区划分、客户/设备分群基线方案。

### 模块度度量（Modularity metric）

- **id**: `modularity`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/modularity/
- **适用场景**: 对已标注社区计算模块度；用于比较不同社区算法或不同参数集的划分质量。

### 模块度优化（Modularity Optimization）

- **id**: `modularity-optimization`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/modularity-optimization/
- **适用场景**: 直接以模块度为目标做社区优化；适合需要显式优化目标而非启发式标签传播的场合。

### 强连通分量（Strongly Connected Components）

- **id**: `strongly-connected-components`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/strongly-connected-components/
- **适用场景**: 有向图中互相可达的最大子集；适合循环依赖检测、交易闭环、组织控制结构分析。

### 三角形计数（Triangle Count）

- **id**: `triangle-count`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/triangle-count/
- **适用场景**: 统计三角形数量（全局/节点）；适合社交黏度、共现强度、图稀疏/稠密对比。

### 弱连通分量（Weakly Connected Components）

- **id**: `wcc`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/wcc/
- **适用场景**: 忽略方向后的连通分量；适合账户团伙归并、孤立子图清理、数据导入完整性检查。

### 近似最大 k 割（Approximate Maximum k-cut）

- **id**: `approx-max-k-cut`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/approx-max-k-cut/
- **适用场景**: 将节点分到 k 组以最大化跨组边权和；适合对抗性分簇、多样化推荐、网络分割实验。

### 说话者-听众标签传播（Speaker-Listener Label Propagation (SLLPA)）

- **id**: `sllpa`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/sllpa/
- **适用场景**: 支持节点属于多个重叠社区；适合社交重叠圈子、兴趣多标签、重叠社群挖掘。

## 3.相似性(Similarity)

### 节点相似度（Node Similarity）

- **id**: `node-similarity`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/node-similarity/
- **适用场景**: 基于邻域 Jaccard 等度量找相似节点对；适合协同过滤候选、重复实体检测、潜在链接生成。

### 过滤节点相似度（Filtered Node Similarity）

- **id**: `filtered-node-similarity`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/filtered-node-similarity/
- **适用场景**: 在源/目标节点集合上限制相似度计算；适合分业务线、分区域的相似推荐以降低计算量。

### K 近邻（K-Nearest Neighbors）

- **id**: `knn`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/knn/
- **适用场景**: 基于节点属性向量找 K 近邻；适合向量召回、冷启动相似用户/商品、后续图算法输入。

### 过滤 K 近邻（Filtered K-Nearest Neighbors）

- **id**: `filtered-knn`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/filtered-knn/
- **适用场景**: 在指定候选集合上做 KNN；适合合规约束下的相似检索、分区内部最近邻。

### 相似度函数（Similarity functions）

- **id**: `similarity-functions`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/similarity-functions/
- **适用场景**: 对数值向量使用 Cosine、Pearson 等度量；适合属性向量直接相似度计算与特征工程。

## 4.路径查找(Path Finding)

### Delta-Stepping 单源最短路径（Delta-Stepping Single-Source Shortest Path）

- **id**: `delta-single-source`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/delta-single-source/
- **适用场景**: 非负权图上的并行单源最短路；适合大规模路网、物流层级距离计算。

### Dijkstra 单对最短路径（Dijkstra Source-Target Shortest Path）

- **id**: `dijkstra-source-target`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/dijkstra-source-target/
- **适用场景**: 非负权单源单宿最短路；适合导航点对点、实时路由查询。

### Dijkstra 单源最短路径（Dijkstra Single-Source Shortest Path）

- **id**: `dijkstra-single-source`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/dijkstra-single-source/
- **适用场景**: 非负权单源到多宿最短路；适合从配送中心到多客户的距离表。

### A* 最短路径（A* Shortest Path）

- **id**: `astar`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/astar/
- **适用场景**: 利用启发式加速目标导向最短路；适合地图坐标启发、游戏寻路。

### Yen K 短路（Yen's k shortest paths）

- **id**: `yens`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/yens/
- **适用场景**: 枚举前 K 条简单最短路；适合备用路由、冗余链路规划、多方案决策。

### 广度优先搜索（Breadth First Search）

- **id**: `bfs`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/bfs/
- **适用场景**: 按层扩展的遍历；适合最近邻发现、层次扩散、浅层影响分析。

### 深度优先搜索（Depth First Search）

- **id**: `dfs`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/dfs/
- **适用场景**: 深度优先遍历；适合路径探索、深度优先的业务规则遍历、快速探针。

### 随机游走（Random Walk）

- **id**: `random-walk`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/random-walk/
- **适用场景**: 生成随机路径样本；适合序列推荐、图正则化、Node2Vec 类游走采样前置。

### Bellman-Ford 单源最短路径（Bellman-Ford Single-Source Shortest Path）

- **id**: `bellman-ford-single-source`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/bellman-ford-single-source/
- **适用场景**: 支持负权边的单源最短路；适合金融净流量、含折扣/惩罚的边权场景（需警惕负环）。

### 最小生成树（Minimum Weight Spanning Tree）

- **id**: `minimum-weight-spanning-tree`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/minimum-weight-spanning-tree/
- **适用场景**: 连接所有节点的最小边权和树；适合网络设计、骨干网低成本连通方案。

### 最小有向 Steiner 树（Minimum Directed Steiner Tree）

- **id**: `directed-steiner-tree`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/directed-steiner-tree/
- **适用场景**: 连接终端集合的有向近似最小代价树；适合多播路由、供应链有向依赖连接优化。

### 最小费用最大流（Minimum cost maximum flow）

- **id**: `min-cost-max-flow`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/min-cost-max-flow/
- **适用场景**: 在容量约束下同时最大化流并最小化费用；适合物流配载、任务指派与成本联合优化。

### 最大流（Maximum flow）

- **id**: `max-flow`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/max-flow/
- **适用场景**: 计算最大可行流；适合管网吞吐量、带宽分配、供需匹配上界评估。

### 有奖 Steiner 树（Prize-Collecting Steiner Tree）

- **id**: `prize-collecting-steiner-tree`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/prize-collecting-steiner-tree/
- **适用场景**: 在连接成本与节点收益间权衡构建子树；适合选择性覆盖高价值客户/地点的网络扩展。

### 最小权重 k 生成树（Minimum Weight k-Spanning Tree）

- **id**: `k-minimum-weight-spanning-tree`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/k-minimum-weight-spanning-tree/
- **适用场景**: 选取 k 个节点形成的近似最小/最大权重生成树；适合局部骨干子网、子区域连接规划。

### 全对最短路径（All Pairs Shortest Path）

- **id**: `all-pairs-shortest-path`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/all-pairs-shortest-path/
- **适用场景**: 计算多源多宿距离矩阵型结果；适合中小规模全局距离特征、OD 矩阵构建。

## 5.DAG 有向无环图算法(DAG Algorithms)

### 拓扑排序（Topological Sort）

- **id**: `topological-sort`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/dag/topological-sort/
- **适用场景**: 给出依赖 DAG 的合法执行顺序；适合任务调度、构建流水线、数据血缘执行计划。

### DAG 最长路径（Longest Path (DAG)）

- **id**: `longest-path-dag`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/dag/longest-path/
- **适用场景**: 在 DAG 上求最长加权路径；适合关键路径分析（CPM）、项目工期最长链。

## 6.节点嵌入(Node Embeddings)

### FastRP（Fast Random Projection (FastRP)）

- **id**: `fastrp`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/fastrp/
- **适用场景**: 快速随机投影嵌入，适合大规模图向量特征、下游 ML 与向量检索的前置表征。

### GraphSAGE（GraphSAGE）

- **id**: `graphsage`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/alpha/graph-sage/
- **适用场景**: 归纳式邻居聚合嵌入，可泛化到新节点；适合动态图、冷启动节点表示与 GNN 管线。

### Node2Vec（Node2Vec）

- **id**: `node2vec`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/node2vec/
- **适用场景**: 基于随机游走的浅层嵌入，刻画同质/结构等价性；适合链路预测、节点分类特征。

### HashGNN（HashGNN）

- **id**: `hashgnn`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/machine-learning/node-embeddings/hashgnn/
- **适用场景**: 无需训练的类 GNN 哈希嵌入，速度快；适合大规模异质图、资源受限下的嵌入特征。

## 7.拓扑链接预测(Link Prediction)

### Adamic-Adar（Adamic Adar）

- **id**: `adamic-adar`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/adamic-adar/
- **适用场景**: 共同邻居按度惩罚的链接分数；适合社交“可能认识谁”、稀疏共同邻居加权。

### 共同邻居（Common Neighbors）

- **id**: `common-neighbors`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/common-neighbors/
- **适用场景**: 统计两端共同邻居数量；适合简单有效的潜在边排序基线。

### 优先连接（Preferential Attachment）

- **id**: `preferential-attachment`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/preferential-attachment/
- **适用场景**: 以端点度乘积为倾向；适合富者愈富假设下的成长网络边预测。

### 资源分配指数（Resource Allocation）

- **id**: `resource-allocation`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/resource-allocation/
- **适用场景**: 共同邻居度倒数和；适合低度共同邻居更“珍贵”的推荐场景。

### 同社区（Same Community）

- **id**: `same-community`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/same-community/
- **适用场景**: 若两端已在同一社区则加分；适合与社区检测联用的简单结构特征。

### 总邻居（Total Neighbors）

- **id**: `total-neighbors`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/total-neighbors/
- **适用场景**: 并集邻居规模；适合粗粒度潜在连接广度评估。

## 8.Pregel API(自定义计算框架)

### Pregel API（Pregel API）

- **id**: `pregel-api`
- **官方文档**: https://neo4j.com/docs/graph-data-science/current/algorithms/pregel-api/
- **适用场景**: 用 Java 扩展自定义顶点中心算法并通过过程暴露；适合库内无现成算法时的二次开发（非 Cypher 即写即用）。
