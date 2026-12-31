# 朝闻的 GitHub 项目索引

自动生成、每周刷新的**公开项目**导航，方便按关键词、语言、热度找到具体项目。

> 生成时间随每次刷新变化；内容由 `scripts/build_wiki.py` 从 GitHub API 抓取，**只收录公开仓库**。

## 从哪里开始

| 想做的事 | 看这里 |
| --- | --- |
| 浏览全部项目一览 | [`wiki/README.md`](wiki/README.md) |
| 按关键词搜 | `grep -ri "关键词" wiki/projects/` |
| 看某个项目详情 | [`wiki/projects/`](wiki/projects/) |
| 拿结构化数据 | [`wiki/_data.json`](wiki/_data.json) |

## 每个项目页包含

元数据（可见性 / 语言 / Star / Fork / 最近推送 / 话题 / License / 仓库地址）、最近一次提交、README 摘录，以及一个人工备注区。

## 检索示例

```bash
# 全文搜（描述、README 摘录、备注都能命中）
grep -ri "微信" wiki/projects/

# 按语言 / 可见性 / 归档状态筛
grep -l "language: Python" wiki/projects/*.md
grep -l "archived: true" wiki/projects/*.md
```

`wiki/_data.json` 是全量结构化数据，字段：`name` / `visibility` / `description` / `category` / `language` / `stars` / `forks` / `archived` / `pushed_at` / `topics` / `license` / `url` / `last_commit`。

## 更新机制

`.github/workflows/weekly-wiki.yml` 每周日 23:00（Asia/Shanghai）运行，也可以在 Actions 页面手动触发。
内容没有实质变化时不写文件、也不产生提交。

手动执行 `python3 scripts/build_wiki.py` 也只收录公开、非 fork 的仓库。`--public-only` 仍兼容。没有可用项目时停止，保留原索引。离线测试可运行 `python3 -m unittest discover -s tests`。

### 保护人工备注

刷新前检查输出目录所属账号和人工区标记。只清理上次索引登记、这次已移除且没有备注的自动页面。页面仍有备注或标记受损时会在写入前停止，请先将备注转移到合适位置。外部自建的文件不会被清理，请勿在公开目录存放私密内容。生成文件逐个替换，整个目录不具有事务性。
