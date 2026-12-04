---
name: weflow-cli
visibility: public
language: Python
stars: 217
forks: 90
last_push: 2026-12-04
category: 微信 / 数据采集
archived: false
updated: 2026-12-04
---

# weflow-cli

> 本地优先的微信数据工具：聊天记录查询导出、公众号日报与个人知识库（MCP 兼容）

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Python |
| ⭐ Star | 217 |
| 🍴 Fork | 90 |
| 最近推送 | 2026-12-04 |
| 话题 | ai, backup, chat-history, cli, export, knowledge-base, mcp, wechat, wechat-exporter, wechat4 |
| License | MIT |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/weflow-cli |

## 最近一次提交

`96faacd` 2026-12-04 — chore(release): 1.26.1 —— 引用回复正文不被截断 + search_chats 索引按需自建 两个 P0 issue 的修复一起发： - **#22**：引用回复（`appty

## README 摘录

𝗪𝗲𝗙𝗹𝗼𝘄 𝗖𝗟𝗜

**简体中文** · [English](./README.en.md)

**把微信变成你的本地第二大脑。** 聊天记录、公众号、收藏、知识库四件事，全部在本机完成——不登录你的账号，也不上传聊天内容。

**[三分钟上手](#三分钟上手)** · **[能力一览](#它替你做什么)** · **[文档](#文档)** · **[更新记录](./CHANGELOG.md)** · **[反馈问题](https://github.com/zhuobichen/weflow-cli/issues)** · **[与同类怎么选](#与同类工具怎么选)**

它替你做什么

微信只让你在客户端里翻。weflow-cli 把这些数据交回你手里，并且**回答微信自己答不上来的问题**。

| 你想做的事 | 命令 |
| 导出聊天记录（HTML / Markdown / JSON / TXT / Excel） | `weflow-cli export "联系人" html` |
| 查某人某段时间说了什么 | `weflow-cli messages "联系人" -n 20` |
| 找一句话在哪说的（可限时间/群聊） | `weflow-cli search-messages -q "关键词" --since 30d` |
| 谁在等我回话 | `weflow-cli awaiting --dry-run` |
| 我答应过谁什么，后来做了没有 | `weflow-cli promises --days 180` |
| 和谁的关系在变淡 | `weflow-c…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
