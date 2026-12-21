---
name: zhaowen-agent
visibility: public
language: Python
stars: 0
forks: 0
last_push: 2026-12-08
category: AI / Agent / 插件
archived: false
updated: 2026-12-21
---

# zhaowen-agent

> 智能体控制经验笔记本：上下文工程、按需 MCP、热重载边界等方法沉淀（存方法不存实现），附练习小工具

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Python |
| ⭐ Star | 0 |
| 🍴 Fork | 0 |
| 最近推送 | 2026-12-08 |
| 话题 | — |
| License | — |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/zhaowen-agent |

## 最近一次提交

`fca4958` 2026-12-08 — docs(05): 把「0 次调用 ≠ 该按需」拆成三类，补「入口型工具」这一种 原来只有一句「0 次的那批不都该删」，举的是下游依赖的例子。但真按数据动手时 还有第二种完全不同的情况，两者处理方式相

## README 摘录

zhaowen-agent

智能体控制经验的笔记本 —— 不是成型产品，是我在真机上把 Agent 跑起来时踩出来的东西：
上下文怎么量、怎么砍，MCP 怎么按需挂，改了配置到底要不要重启，等等。
另有一些练习性质的小工具、小服务，随手做完就放这里。

这个库与 zhaowen-dsh 的界限

存**方法**，不存**实现**。判据：**换到别的项目还成立 → 放这里；必须引用某个仓库的文件名/行号/提交 → 放 zhaowen-dsh。**

- 这里：`context-engineering/`（怎么量上下文、杠杆、按需 MCP、事件自激的稳态指纹与审查清单）
- 那边：插件代码、与实现绑定的规范、事故的**证据与复现**
- 同一件事两边都写时：事实在 dsh，规则在这里，互相链接，**不复制正文**

目录

| 目录 | 是什么 |
| [`context-engineering/`](context-engineering/) | **上下文管理**：一个会话的 prompt 到底被谁吃掉、怎么量、三条可用的杠杆、热重载与冷重启的边界 |
| [`mcp-index/tencent-docs-index/`](mcp-index/tencent-docs-index/) | 练习产品：把「251 个工具 / 11.5 万 token」的远端 MCP 收成 3 个工具的索引 + 分派器 |

一句话结论（上下文那件事）

一个 DSH 会话的首个请求实测 **185,541 token**，其中：

- **工具 schema 96.7%**（473 个工具，51…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
