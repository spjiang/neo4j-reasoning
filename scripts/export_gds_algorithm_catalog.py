#!/usr/bin/env python3
"""Generate docs/algorithms catalog (JSON + Markdown) from curated GDS algorithm metadata.

Official algorithm index: https://neo4j.com/docs/graph-data-science/current/algorithms/
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "algorithms"

# (id, category, name_en, name_zh, official_url, scenarios_zh)
ENTRIES: list[tuple[str, str, str, str, str, str]] = [
    # --- Centrality ---
    (
        "article-rank",
        "centrality",
        "Article Rank",
        "文章排名",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/article-rank/",
        "引文/推荐类网络中衡量节点影响力的 PageRank 变体；边权重越大的邻居对得分贡献越大。适合论文引用、内容传播权重不均的场景。",
    ),
    (
        "articulation-points",
        "centrality",
        "Articulation Points",
        "割点",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/articulation-points/",
        "找出删除后会增加连通分量的关键节点；用于网络韧性、单点故障识别、关键基础设施保护。",
    ),
    (
        "betweenness-centrality",
        "centrality",
        "Betweenness Centrality",
        "介数中心性",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/betweenness-centrality/",
        "衡量节点在最短路径上的“桥梁”程度；适合路由/物流枢纽发现、信息中介识别、供应链瓶颈分析。",
    ),
    (
        "bridges",
        "centrality",
        "Bridges",
        "桥边",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/bridges/",
        "找出删除后会分裂图的关键边；用于通信骨干单链路风险、关键依赖关系审计。",
    ),
    (
        "celf",
        "centrality",
        "CELF",
        "CELF 影响力最大化",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/celf/",
        "在独立级联等传播模型下近似选择 k 个种子节点以最大化影响范围；适合营销投放、谣言干预点选取。",
    ),
    (
        "closeness-centrality",
        "centrality",
        "Closeness Centrality",
        "紧密中心性",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/closeness-centrality/",
        "节点到其余节点平均距离的倒数；适合设施选址（急救站、数据中心）、平均可达性评估。",
    ),
    (
        "degree-centrality",
        "centrality",
        "Degree Centrality",
        "度中心性",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/degree-centrality/",
        "按度数衡量直接连接规模；适合快速筛查超级节点、冷启动热门检测。",
    ),
    (
        "eigenvector-centrality",
        "centrality",
        "Eigenvector Centrality",
        "特征向量中心性",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/eigenvector-centrality/",
        "邻居重要性递归加权；适合“被重要节点指向”的声望模型（学术合作、社交精英圈）。",
    ),
    (
        "page-rank",
        "centrality",
        "PageRank",
        "PageRank",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/page-rank/",
        "经典链接分析，衡量随机游走下的稳态访问概率；适合网页排序、引用网络、推荐系统基础特征。",
    ),
    (
        "harmonic-centrality",
        "centrality",
        "Harmonic Centrality",
        "谐波中心性",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/harmonic-centrality/",
        "紧密中心性的变体，对不连通图更稳健（不可达距离按 0 处理）；适合城市服务覆盖、断连网络可达性。",
    ),
    (
        "hits",
        "centrality",
        "HITS",
        "HITS",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/hits/",
        "同时给出 Hub 与 Authority 分数；适合有向超链接网络的主题发现与双向重要性刻画。",
    ),
    # --- Community detection ---
    (
        "clique-counting",
        "community",
        "Clique Counting",
        "团计数",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/clique-counting/",
        "统计节点参与的 k-团数量（≥3）；适合密集社交核、协同团伙、拓扑聚簇强度分析。",
    ),
    (
        "conductance",
        "community",
        "Conductance metric",
        "导纳度量",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/conductance/",
        "评估给定社区划分的边界稀疏程度；常与 Louvain/Leiden 联用作社区质量打分与对比。",
    ),
    (
        "hdbscan",
        "community",
        "HDBSCAN",
        "HDBSCAN",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/hdbscan/",
        "基于节点属性向量做密度聚类；适合属性+结构混合的客群/异常簇发现（需向量特征）。",
    ),
    (
        "k-core",
        "community",
        "K-Core Decomposition",
        "K 核分解",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/k-core/",
        "按最小度阈值层层剥离；适合发现坚韧子图、游戏公会核心、学术合作硬核圈。",
    ),
    (
        "k1coloring",
        "community",
        "K-1 Coloring",
        "K-1 着色",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/k1coloring/",
        "快速近似图着色用于并行调度、资源冲突拆分；适合任务分配、频谱/时隙规划近似解。",
    ),
    (
        "kmeans",
        "community",
        "K-Means Clustering",
        "K 均值聚类",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/kmeans/",
        "仅用节点属性向量聚类（忽略边）；适合属性驱动的市场分群、与图算法结果后处理组合。",
    ),
    (
        "label-propagation",
        "community",
        "Label Propagation",
        "标签传播",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/label-propagation/",
        "极快的社区发现，适合超大规模初筛、实时社区漂移监测、弱监督社区初始化。",
    ),
    (
        "leiden",
        "community",
        "Leiden",
        "Leiden",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/leiden/",
        "Louvain 改进，社区划分更稳定；适合高质量模块度优化、需要可重复社区边界的分析。",
    ),
    (
        "local-clustering-coefficient",
        "community",
        "Local Clustering Coefficient",
        "局部聚类系数",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/local-clustering-coefficient/",
        "衡量节点邻域三角闭合程度；适合好友圈紧密程度、欺诈环局部密度信号。",
    ),
    (
        "louvain",
        "community",
        "Louvain",
        "Louvain",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/louvain/",
        "经典模块度优化社区发现；适合通用网络社区划分、客户/设备分群基线方案。",
    ),
    (
        "modularity",
        "community",
        "Modularity metric",
        "模块度度量",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/modularity/",
        "对已标注社区计算模块度；用于比较不同社区算法或不同参数集的划分质量。",
    ),
    (
        "modularity-optimization",
        "community",
        "Modularity Optimization",
        "模块度优化",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/modularity-optimization/",
        "直接以模块度为目标做社区优化；适合需要显式优化目标而非启发式标签传播的场合。",
    ),
    (
        "strongly-connected-components",
        "community",
        "Strongly Connected Components",
        "强连通分量",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/strongly-connected-components/",
        "有向图中互相可达的最大子集；适合循环依赖检测、交易闭环、组织控制结构分析。",
    ),
    (
        "triangle-count",
        "community",
        "Triangle Count",
        "三角形计数",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/triangle-count/",
        "统计三角形数量（全局/节点）；适合社交黏度、共现强度、图稀疏/稠密对比。",
    ),
    (
        "wcc",
        "community",
        "Weakly Connected Components",
        "弱连通分量",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/wcc/",
        "忽略方向后的连通分量；适合账户团伙归并、孤立子图清理、数据导入完整性检查。",
    ),
    (
        "approx-max-k-cut",
        "community",
        "Approximate Maximum k-cut",
        "近似最大 k 割",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/approx-max-k-cut/",
        "将节点分到 k 组以最大化跨组边权和；适合对抗性分簇、多样化推荐、网络分割实验。",
    ),
    (
        "sllpa",
        "community",
        "Speaker-Listener Label Propagation (SLLPA)",
        "说话者-听众标签传播",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/sllpa/",
        "支持节点属于多个重叠社区；适合社交重叠圈子、兴趣多标签、重叠社群挖掘。",
    ),
    # --- Similarity ---
    (
        "node-similarity",
        "similarity",
        "Node Similarity",
        "节点相似度",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/node-similarity/",
        "基于邻域 Jaccard 等度量找相似节点对；适合协同过滤候选、重复实体检测、潜在链接生成。",
    ),
    (
        "filtered-node-similarity",
        "similarity",
        "Filtered Node Similarity",
        "过滤节点相似度",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/filtered-node-similarity/",
        "在源/目标节点集合上限制相似度计算；适合分业务线、分区域的相似推荐以降低计算量。",
    ),
    (
        "knn",
        "similarity",
        "K-Nearest Neighbors",
        "K 近邻",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/knn/",
        "基于节点属性向量找 K 近邻；适合向量召回、冷启动相似用户/商品、后续图算法输入。",
    ),
    (
        "filtered-knn",
        "similarity",
        "Filtered K-Nearest Neighbors",
        "过滤 K 近邻",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/filtered-knn/",
        "在指定候选集合上做 KNN；适合合规约束下的相似检索、分区内部最近邻。",
    ),
    (
        "similarity-functions",
        "similarity",
        "Similarity functions",
        "相似度函数",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/similarity-functions/",
        "对数值向量使用 Cosine、Pearson 等度量；适合属性向量直接相似度计算与特征工程。",
    ),
    # --- Path finding ---
    (
        "delta-single-source",
        "pathfinding",
        "Delta-Stepping Single-Source Shortest Path",
        "Delta-Stepping 单源最短路径",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/delta-single-source/",
        "非负权图上的并行单源最短路；适合大规模路网、物流层级距离计算。",
    ),
    (
        "dijkstra-source-target",
        "pathfinding",
        "Dijkstra Source-Target Shortest Path",
        "Dijkstra 单对最短路径",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/dijkstra-source-target/",
        "非负权单源单宿最短路；适合导航点对点、实时路由查询。",
    ),
    (
        "dijkstra-single-source",
        "pathfinding",
        "Dijkstra Single-Source Shortest Path",
        "Dijkstra 单源最短路径",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/dijkstra-single-source/",
        "非负权单源到多宿最短路；适合从配送中心到多客户的距离表。",
    ),
    (
        "astar",
        "pathfinding",
        "A* Shortest Path",
        "A* 最短路径",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/astar/",
        "利用启发式加速目标导向最短路；适合地图坐标启发、游戏寻路。",
    ),
    (
        "yens",
        "pathfinding",
        "Yen's k shortest paths",
        "Yen K 短路",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/yens/",
        "枚举前 K 条简单最短路；适合备用路由、冗余链路规划、多方案决策。",
    ),
    (
        "bfs",
        "pathfinding",
        "Breadth First Search",
        "广度优先搜索",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/bfs/",
        "按层扩展的遍历；适合最近邻发现、层次扩散、浅层影响分析。",
    ),
    (
        "dfs",
        "pathfinding",
        "Depth First Search",
        "深度优先搜索",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/dfs/",
        "深度优先遍历；适合路径探索、深度优先的业务规则遍历、快速探针。",
    ),
    (
        "random-walk",
        "pathfinding",
        "Random Walk",
        "随机游走",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/random-walk/",
        "生成随机路径样本；适合序列推荐、图正则化、Node2Vec 类游走采样前置。",
    ),
    (
        "bellman-ford-single-source",
        "pathfinding",
        "Bellman-Ford Single-Source Shortest Path",
        "Bellman-Ford 单源最短路径",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/bellman-ford-single-source/",
        "支持负权边的单源最短路；适合金融净流量、含折扣/惩罚的边权场景（需警惕负环）。",
    ),
    (
        "minimum-weight-spanning-tree",
        "pathfinding",
        "Minimum Weight Spanning Tree",
        "最小生成树",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/minimum-weight-spanning-tree/",
        "连接所有节点的最小边权和树；适合网络设计、骨干网低成本连通方案。",
    ),
    (
        "directed-steiner-tree",
        "pathfinding",
        "Minimum Directed Steiner Tree",
        "最小有向 Steiner 树",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/directed-steiner-tree/",
        "连接终端集合的有向近似最小代价树；适合多播路由、供应链有向依赖连接优化。",
    ),
    (
        "min-cost-max-flow",
        "pathfinding",
        "Minimum cost maximum flow",
        "最小费用最大流",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/min-cost-max-flow/",
        "在容量约束下同时最大化流并最小化费用；适合物流配载、任务指派与成本联合优化。",
    ),
    (
        "max-flow",
        "pathfinding",
        "Maximum flow",
        "最大流",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/max-flow/",
        "计算最大可行流；适合管网吞吐量、带宽分配、供需匹配上界评估。",
    ),
    (
        "prize-collecting-steiner-tree",
        "pathfinding",
        "Prize-Collecting Steiner Tree",
        "有奖 Steiner 树",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/prize-collecting-steiner-tree/",
        "在连接成本与节点收益间权衡构建子树；适合选择性覆盖高价值客户/地点的网络扩展。",
    ),
    (
        "k-minimum-weight-spanning-tree",
        "pathfinding",
        "Minimum Weight k-Spanning Tree",
        "最小权重 k 生成树",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/k-minimum-weight-spanning-tree/",
        "选取 k 个节点形成的近似最小/最大权重生成树；适合局部骨干子网、子区域连接规划。",
    ),
    (
        "all-pairs-shortest-path",
        "pathfinding",
        "All Pairs Shortest Path",
        "全对最短路径",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/all-pairs-shortest-path/",
        "计算多源多宿距离矩阵型结果；适合中小规模全局距离特征、OD 矩阵构建。",
    ),
    # --- DAG ---
    (
        "topological-sort",
        "dag",
        "Topological Sort",
        "拓扑排序",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/dag/topological-sort/",
        "给出依赖 DAG 的合法执行顺序；适合任务调度、构建流水线、数据血缘执行计划。",
    ),
    (
        "longest-path-dag",
        "dag",
        "Longest Path (DAG)",
        "DAG 最长路径",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/dag/longest-path/",
        "在 DAG 上求最长加权路径；适合关键路径分析（CPM）、项目工期最长链。",
    ),
    # --- Node embeddings ---
    (
        "fastrp",
        "embeddings",
        "Fast Random Projection (FastRP)",
        "FastRP",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/fastrp/",
        "快速随机投影嵌入，适合大规模图向量特征、下游 ML 与向量检索的前置表征。",
    ),
    (
        "graphsage",
        "embeddings",
        "GraphSAGE",
        "GraphSAGE",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/alpha/graph-sage/",
        "归纳式邻居聚合嵌入，可泛化到新节点；适合动态图、冷启动节点表示与 GNN 管线。",
    ),
    (
        "node2vec",
        "embeddings",
        "Node2Vec",
        "Node2Vec",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/node2vec/",
        "基于随机游走的浅层嵌入，刻画同质/结构等价性；适合链路预测、节点分类特征。",
    ),
    (
        "hashgnn",
        "embeddings",
        "HashGNN",
        "HashGNN",
        "https://neo4j.com/docs/graph-data-science/current/machine-learning/node-embeddings/hashgnn/",
        "无需训练的类 GNN 哈希嵌入，速度快；适合大规模异质图、资源受限下的嵌入特征。",
    ),
    # --- Topological link prediction (functions) ---
    (
        "adamic-adar",
        "link-prediction",
        "Adamic Adar",
        "Adamic-Adar",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/adamic-adar/",
        "共同邻居按度惩罚的链接分数；适合社交“可能认识谁”、稀疏共同邻居加权。",
    ),
    (
        "common-neighbors",
        "link-prediction",
        "Common Neighbors",
        "共同邻居",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/common-neighbors/",
        "统计两端共同邻居数量；适合简单有效的潜在边排序基线。",
    ),
    (
        "preferential-attachment",
        "link-prediction",
        "Preferential Attachment",
        "优先连接",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/preferential-attachment/",
        "以端点度乘积为倾向；适合富者愈富假设下的成长网络边预测。",
    ),
    (
        "resource-allocation",
        "link-prediction",
        "Resource Allocation",
        "资源分配指数",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/resource-allocation/",
        "共同邻居度倒数和；适合低度共同邻居更“珍贵”的推荐场景。",
    ),
    (
        "same-community",
        "link-prediction",
        "Same Community",
        "同社区",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/same-community/",
        "若两端已在同一社区则加分；适合与社区检测联用的简单结构特征。",
    ),
    (
        "total-neighbors",
        "link-prediction",
        "Total Neighbors",
        "总邻居",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/topological-link-prediction/total-neighbors/",
        "并集邻居规模；适合粗粒度潜在连接广度评估。",
    ),
    # --- Pregel ---
    (
        "pregel-api",
        "pregel",
        "Pregel API",
        "Pregel API",
        "https://neo4j.com/docs/graph-data-science/current/algorithms/pregel-api/",
        "用 Java 扩展自定义顶点中心算法并通过过程暴露；适合库内无现成算法时的二次开发（非 Cypher 即写即用）。",
    ),
]


def build_records() -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    for id_, category, name_en, name_zh, url, scen in ENTRIES:
        out.append(
            {
                "id": id_,
                "category": category,
                "name_en": name_en,
                "name_zh": name_zh,
                "official_url": url,
                "scenarios_zh": scen,
            }
        )
    return out


def write_json(records: list[dict[str, str]]) -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    path = DOCS / "gds_catalog.json"
    path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_markdown(records: list[dict[str, str]]) -> None:
    lines: list[str] = [
        "# Neo4j GDS 算法与适用场景",
        "",
        "本页由 `scripts/export_gds_algorithm_catalog.py` 根据官方算法索引整理，侧重**何时选用**；具体语法、执行模式与配置以官方手册为准。",
        "",
        "- 官方算法总览：[Graph algorithms](https://neo4j.com/docs/graph-data-science/current/algorithms/)",
        "- 机器可读清单：同目录下的 `gds_catalog.json`（供 FastAPI `/v1/gds/catalog` 使用）",
        "",
        "> 说明：GDS 中算法以 `CALL gds.*` 等形式运行，通常需先 `gds.graph.project`（或 Cypher projection）将图载入内存目录；本仓库的 `POST /v1/cypher` 与演示接口用于本地验证。",
        "",
    ]
    by_cat: dict[str, list[dict[str, str]]] = {}
    for r in records:
        by_cat.setdefault(r["category"], []).append(r)

    order = [
        "centrality",
        "community",
        "similarity",
        "pathfinding",
        "dag",
        "embeddings",
        "link-prediction",
        "pregel",
    ]
    titles = {
        "centrality": "中心性",
        "community": "社区检测",
        "similarity": "相似性",
        "pathfinding": "路径查找",
        "dag": "DAG 算法",
        "embeddings": "节点嵌入",
        "link-prediction": "拓扑链接预测",
        "pregel": "Pregel API",
    }
    for cat in order:
        items = by_cat.get(cat, [])
        if not items:
            continue
        lines.append(f"## {titles.get(cat, cat)}")
        lines.append("")
        for r in items:
            lines.append(f"### {r['name_zh']}（{r['name_en']}）")
            lines.append("")
            lines.append(f"- **id**: `{r['id']}`")
            lines.append(f"- **官方文档**: {r['official_url']}")
            lines.append(f"- **适用场景**: {r['scenarios_zh']}")
            lines.append("")
    (DOCS / "GDS-ALGORITHMS.md").write_text("\n".join(lines), encoding="utf-8")


def write_readme() -> None:
    text = """# docs/algorithms

本目录收录 Neo4j **Graph Data Science（GDS）** 官方算法清单的本地化摘要：

| 文件 | 说明 |
|------|------|
| [GDS-ALGORITHMS.md](GDS-ALGORITHMS.md) | 按类别列出算法及**适用场景**（人类阅读） |
| [gds_catalog.json](gds_catalog.json) | 同上内容的结构化数据（程序/API 消费） |

- 官方入口：[Graph algorithms](https://neo4j.com/docs/graph-data-science/current/algorithms/)

更新方式：在仓库根目录执行

```bash
python scripts/export_gds_algorithm_catalog.py
```

"""
    (DOCS / "README.md").write_text(text, encoding="utf-8")


def main() -> None:
    records = build_records()
    write_json(records)
    write_markdown(records)
    write_readme()
    print(f"Wrote {len(records)} entries to {DOCS}")


if __name__ == "__main__":
    main()
