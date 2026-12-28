---
name: weflow-cli
visibility: public
language: Python
stars: 352
forks: 134
last_push: 2026-12-27
category: 微信 / 数据采集
archived: false
updated: 2026-12-28
---

# weflow-cli

> 本地优先的微信数据工具与 AI 接入平台：聊天记录、收藏与朋友圈、公众号日报、知识库、年度报告；CLI + 本地阅读器 + MCP

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Python |
| ⭐ Star | 352 |
| 🍴 Fork | 134 |
| 最近推送 | 2026-12-27 |
| 话题 | ai, backup, chat-history, cli, export, knowledge-base, mcp, wechat, wechat-exporter, wechat4 |
| License | MIT |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/weflow-cli |

## 最近一次提交

`724aa30` 2026-12-27 — feat(brand): 品牌资产升级与 README 通用平台定位重构（D-266） - 品牌资产：新蓝发吉祥物 + 终端气泡 + weflow-cli 字标（源图入库 docs/assets/br

## README 摘录

把微信里的数据，变成可检索、可阅读、可交给 AI 的本地资产。

品牌与定位

**weflow-cli 是本地优先的微信数据工具与 AI 接入平台。** 它把散落在微信里的聊天记录、收藏、朋友圈、公众号文章和阅读痕迹，整理成可检索、可导出、可翻阅的内容；同一套只读能力通过命令行、HTTP API 与 MCP 交给自己的 Agent。默认不登录你的账号、不上传聊天内容、无内置遥测。

- **数据在自己的电脑上**：数据库一律只读打开；导出、日报、年报和索引都落在本地。可用 `readVisibility` 限制可见会话，默认关闭。
- **三种使用方式**：终端命令与 JSON、本地浏览器页面（日报阅读器、导出网页、交互年报）、MCP / 内置助手。
- **AI 是可选层**：`ask`、知识库问答、MCP 与助手按需接入自己的模型；不发工具调用外的地方就不出网，详见 [安全说明](./SECURITY.md)。
- 本项目与微信、腾讯无官方隶属关系；请只处理本人或明确获授权的数据。

与同类工具怎么选

| 使用方式 | weflow-cli | 适合谁 |
| 浏览器阅读 | 日报、导出网页、年度报告 | 喜欢直接翻阅的人 |
| 命令行与 JSON | 可组合的查询和导出命令 | 需要定期归档或处理数据的人 |
| MCP 接入 | ✅ 47 个工具 | 希望用自己的 Agent 查询的人 |

偏好双击启动的桌面应用，可以看看 [WeFlow](https://github.com/hicccc77/WeFlow) 和 [Moect](https://github.…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
