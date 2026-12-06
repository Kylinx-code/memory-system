# 🧠 Memory System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="License">
  <img src="https://img.shields.io/badge/Status-Phase%201%20Complete-success?style=flat-square" alt="Status">
  <img src="https://img.shields.io/badge/Tests-9%20passed-brightgreen?style=flat-square" alt="Tests">
</p>

<p align="center">
  <strong>AI 驱动的个人学习记忆系统</strong><br>
  终端对话即学习 · 知识自动提取 · 艾宾浩斯间隔复习
</p>

---

## 📖 简介

Memory System 是一个本地优先的个人知识管理工具。在终端中通过对话学习时，系统会**自动识别并提取知识点**，生成结构化的 Markdown 笔记，并根据艾宾浩斯遗忘曲线智能安排复习。

### 核心理念

- **对话即输入** — 不需要手动整理笔记，聊天就是学习
- **自动结构化** — 系统自动将零散对话转化为有组织的知识卡片
- **间隔复习** — 内置艾宾浩斯遗忘曲线算法，在最佳时机提醒复习

---

## 🏗 架构

```
┌─────────────────────────────────────────────────┐
│                  CLI 对话入口                      │
│          (cli.py — 交互式终端界面)                  │
├─────────────────────────────────────────────────┤
│                 知识提取引擎                        │
│     (engine/extractor.py — 规则/LLM 提取)          │
├──────────────────┬──────────────────────────────┤
│   SQLite 索引库   │     Markdown 知识本体          │
│  (memory.db)     │   (~/.memory-system/knowledge/)│
├──────────────────┼──────────────────────────────┤
│   艾宾浩斯复习    │      ChromaDB 向量库            │
│ (review_schedule)│   (~/.memory-system/chroma_db/)│
└──────────────────┴──────────────────────────────┘
```

### 数据存储

所有数据存储在 `~/.memory-system/` 目录下：

| 目录/文件 | 用途 |
|-----------|------|
| `knowledge/` | Markdown 知识笔记（带 YAML frontmatter） |
| `fragments/` | 闪念笔记（临时想法记录） |
| `profile/` | 用户画像数据 |
| `memory.db` | SQLite 知识索引 |
| `chroma_db/` | ChromaDB 向量数据库 |

---

## 🚀 快速开始

### 环境要求

- Python 3.9+
- pip

### 安装

```bash
git clone https://github.com/Kylinx-code/memory-system.git
cd memory-system/memory-system
pip install -r requirements.txt
```

### 启动

```bash
python cli.py
```

### 使用示例

```
💬 你: 艾宾浩斯遗忘曲线（Ebbinghaus Forgetting Curve）是指遗忘在学习后立即开始，且速度不均匀的规律。

🤖 记忆系统: 收到。我来帮你梳理一下...
   ✅ 已提取 1 条新知识：
      📄 艾宾浩斯遗忘曲线 [概念提取]

💬 你: #note 今天学到的间隔重复法很有意思
📝 闪念笔记已保存 → ~/.memory-system/fragments/fragment-20260523-203000.md

💬 你: /stats

📊 知识库概况：
   总计：3 条知识
   学习中：3 条
   已掌握：0 条

   最近的知识：
   - [learning] 艾宾浩斯遗忘曲线
   - [learning] CAP定理
   - [learning] 对话要点
```

---

## 📋 命令

| 命令 | 说明 |
|------|------|
| 直接输入文字 | 开始对话学习，系统自动提取知识点 |
| `#note 内容` | 快速记录闪念笔记 |
| `/stats` | 查看知识库统计概况 |
| `/quit` | 退出对话 |

---

## 🧪 运行测试

```bash
python -m pytest tests/ -v
```

---

## 🗺 路线图

- [x] **Phase 1** — 知识库基础 + 对话提取器（当前）
- [ ] **Phase 2** — LLM 集成：接入 AI 模型提升提取精度
- [ ] **Phase 3** — 艾宾浩斯复习系统：主动推送复习提醒
- [ ] **Phase 4** — 知识图谱：自动建立知识点之间的关联
- [ ] **Phase 5** — 用户画像：分析学习模式，个性化推荐

---

## 📁 项目结构

```
memory-system/
├── cli.py                  # CLI 对话入口
├── config.py               # 配置模块
├── requirements.txt        # 依赖文件
├── db/
│   ├── __init__.py
│   ├── schema.py           # SQLite 数据库 Schema
│   └── operations.py       # 数据库 CRUD 操作
├── engine/
│   ├── __init__.py
│   └── extractor.py        # 知识提取引擎
├── knowledge/
│   ├── __init__.py
│   └── note.py             # 笔记模型（模板/frontmatter/保存）
├── prompts/
│   └── extract_prompt.md   # LLM 提取提示模板
└── tests/
    ├── test_db.py          # 数据库测试
    ├── test_extractor.py   # 提取器测试
    └── test_cli.py         # CLI 测试
```

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！请查看 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

## 📄 License

MIT © 2026 [Kylinx-code](https://github.com/Kylinx-code)
