---
name: weflow-cli
visibility: public
language: Python
stars: 235
forks: 93
last_push: 2026-12-08
category: 微信 / 数据采集
archived: false
updated: 2026-12-09
---

# weflow-cli

> 本地优先的微信数据工具：聊天记录查询导出、公众号日报与个人知识库（MCP 兼容）

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Python |
| ⭐ Star | 235 |
| 🍴 Fork | 93 |
| 最近推送 | 2026-12-08 |
| 话题 | ai, backup, chat-history, cli, export, knowledge-base, mcp, wechat, wechat-exporter, wechat4 |
| License | MIT |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/weflow-cli |

## 最近一次提交

`ef57d76` 2026-12-08 — fix(agent): 数量问法改派 get_stats、zstd 解压上限、探针可复跑 (agent-v1.0.17) 实机测试带出的三处问题 + 一处加固，连同对应文档。 ## 1. 「我有多少个

## README 摘录

**把微信变成你的本地第二大脑。** 聊天记录、公众号、收藏、知识库四件事，全部在本机完成——不登录你的账号，也不上传聊天内容。

**[30 秒看懂](#30-秒看懂)** · **[三分钟上手](#三分钟上手)** · **[能力一览](#能力一览)** · **[文档](#文档)** · **[更新记录](./CHANGELOG.md)** · **[反馈问题](https://github.com/zhuobichen/weflow-cli/issues)** · **[与同类怎么选](#与同类工具怎么选)**

30 秒看懂

微信只让你在客户端里翻。weflow-cli 把这些数据交回你手里，并且**回答微信自己答不上来的问题**。

装好后，最常用的三件事：

weflow-cli export "联系人A" html              # 把一段聊天导出成可分享的网页
weflow-cli search-messages -q "关键词" --since 30d   # 全库找一句话在哪说的
weflow-cli ask "上个月我答应过谁什么"          # 用自然语言问，每条结论挂原话

它不做图形界面，把力气花在**让聊天记录变成能被脚本和 AI 调用的数据**：40 个助手工具；MCP 接口共 36 个工具（32 个由助手工具派生 + 4 个手写），接进 Claude Code 等 AI 编辑器。

效果一览

**一次问答，结论挂得住原话**（`ask` 的判定与组句都在本机，只有问题本身出网选路由）：

$ weflow-cli as…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
