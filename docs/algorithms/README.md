# docs/algorithms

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

