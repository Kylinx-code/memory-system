# 🧠 记忆系统 (Memory System)

AI 驱动的个人学习记忆系统。通过终端对话，自动提取知识点、建立关联、安排艾宾浩斯复习。

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 启动对话
python cli.py
```

## 命令

| 命令 | 说明 |
|------|------|
| 直接输入 | 对话学习，系统自动提取知识 |
| `#note 内容` | 快速闪念笔记 |
| `/stats` | 查看知识库概况 |
| `/quit` | 退出 |

## 数据目录

所有数据存储在 `~/.memory-system/`：

- `knowledge/` - Markdown 知识笔记
- `fragments/` - 闪念笔记
- `profile/` - 用户画像
- `memory.db` - SQLite 索引库
- `chroma_db/` - 向量数据库
