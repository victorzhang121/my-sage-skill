# 🤖 Sage AI — 阅读伴侣智能助手

> 一个专为深度阅读设计的 AI 助手，支持「思想解药、偏好发现、书单生成、陪读对话」四种模式。

[English](README_EN.md) | 中文

---

## ✨ 核心特色

### 💊 思想解毒（Antidote）
读完某本书感到困惑或迷茫？Sage 能识别你的思想状态，推荐真正能「接住」这种状态的解药书。

> 📖 推荐书籍：《西西弗神话》— 阿尔贝·加缪  
> 💊 解毒原因：加缪直面荒谬却不逃避，用西西弗推石上山的隐喻告诉你——承认无意义之后，仍可热烈地活着。

### 🔍 偏好发现（Prefer）
通过对话了解你的阅读偏好，帮你发现真正适合的书。

### 📋 书单生成（List）
为任意主题规划系统阅读路线，从入门到高阶，循序渐进。

### 📖 陪读对话（Read）
选一本正在读的书，Sage 陪你深度讨论，解答难点，引导思考。

---

## 🏗️ 项目结构

```
sage-ai-skill/
├── frontend/               # 前端（纯 HTML/CSS/JS）
│   └── index.html          # Sage 对话界面
├── backend/                # 后端（FastAPI + Python）
│   ├── sage.py             # 对话路由 + 千问 API 调用
│   └── requirements.txt    # Python 依赖
├── examples/               # 使用示例
│   ├── antidote-example.md # 思想解毒对话示例
│   ├── list-example.md     # 书单生成示例
│   └── read-example.md     # 陪读对话示例
├── .env.example            # 环境变量模板
├── .gitignore
├── Dockerfile              # Docker 镜像定义
├── docker-compose.yml      # 一键启动配置
├── pyproject.toml         # Python 项目配置
├── README.md
├── README_EN.md
└── LICENSE
```

---

## 🚀 快速开始

### 方式一：前端直连（无需后端）

```bash
# 直接用浏览器打开
open frontend/index.html

# 或启动简单服务器
cd frontend && python -m http.server 8080
# 访问 http://localhost:8080
```

> ⚠️ 前端需要配置阿里云千问 API Key（免费可用）

### 方式二：后端模式（FastAPI）

```bash
cd backend
pip install -r requirements.txt

# 设置环境变量
export QWEN_API_KEY="sk-你的千问API密钥"

# 启动
uvicorn sage:app --reload --port 8001
# API 文档：http://localhost:8001/docs
```

### 方式三：Docker（推荐）

```bash
# 1. 构建镜像
docker build -t sage-ai-skill .

# 2. 运行容器
docker run -d \
  -p 8001:8001 \
  -e QWEN_API_KEY="sk-你的千问API密钥" \
  --name sage-ai \
  sage-ai-skill
```

### 方式四：Docker Compose 一键启动

```bash
# 1. 复制环境变量模板
cp .env.example .env
# 编辑 .env，填入你的 QWEN_API_KEY

# 2. 一键启动（后端 + 前端）
docker-compose up -d

# 访问：
# - 前端：http://localhost:8080
# - 后端 API 文档：http://localhost:8001/docs
```

---

## ⚙️ 配置说明

### 前端配置（`frontend/index.html`）

```javascript
// 第 20-23 行左右
const API_KEY = "你的千问API密钥";        // 前端直连模式（游客）
const BACKEND  = "http://127.0.0.1:8001"; // 后端地址（登录用户）
```

### 后端配置（`backend/sage.py`）

```python
# 第 41-42 行
API_KEY = "你的千问API密钥"
MODEL   = "qwen-plus"   # 或 "qwen-turbo"（更快更便宜）
```

> 🔑 获取千问 API Key：https://dashscope.aliyun.com/

---

## 📡 API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| `GET` | `/sage/conversations` | 获取对话列表 |
| `POST` | `/sage/conversations` | 创建新对话 |
| `GET` | `/sage/conversations/{id}/messages` | 获取对话消息 |
| `POST` | `/sage/chat` | 发送消息（存档） |
| `DELETE` | `/sage/conversations/{id}` | 删除对话 |

---

## 🗄️ 数据库表结构

```sql
-- 对话表
CREATE TABLE sage_conversations (
    id         INTEGER PRIMARY KEY,
    user_id    INTEGER NOT NULL,
    title      TEXT    NOT NULL DEFAULT '新对话',
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 消息表
CREATE TABLE sage_messages (
    id              INTEGER PRIMARY KEY,
    conversation_id INTEGER NOT NULL,
    role            TEXT    NOT NULL,  -- "user" / "assistant"
    content         TEXT    NOT NULL,
    created_at      DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

---

## 💡 思想解毒机制详解

这是 Sage 最核心的特色功能。

### 工作原理

1. 用户描述读完某本书后的困惑/焦虑/迷茫
2. Sage 识别其**思想状态**（如：虚无主义焦虑、存在危机、意义感缺失）
3. 推荐一本真正能「接住」这种状态的**解药书**
4. 解释为什么这本书能帮助用户

### 推荐格式

```
📖 推荐书籍：《书名》— 作者
💊 解毒原因：[2-3句话解释为什么这本书能帮助用户]
```

### 为什么叫「思想解毒」

> 不是简单地推荐「轻松一下」的书，而是真正在思想上给予支撑。  
> 就像中毒了需要解毒剂，思想卡住了需要能够「接住」你的书。

---

## 📦 四种模式对比

| 模式 | 图标 | 用途 | 适合场景 |
|------|------|------|----------|
| 思想解毒 | 💊 | 推荐解药书 | 读完书感到困惑/焦虑/迷茫 |
| 偏好发现 | 🔍 | 了解阅读喜好 | 不知道自己喜欢什么书 |
| 书单生成 | 📋 | 系统阅读路线 | 想深入学习某个主题 |
| 陪读对话 | 📖 | 深度讨论书籍 | 正在读某本书，想深入讨论 |

---

## 🛠️ 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | 原生 HTML + CSS + JavaScript（无框架依赖） |
| 后端 | FastAPI + SQLAlchemy |
| AI 模型 | 阿里云千问（qwen-plus） |
| 数据库 | SQLite / PostgreSQL |

---

## 📸 截图

> 欢迎提交截图 PR！

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

**特别欢迎：**
- 新的 Sage 模式（如「作者模拟对话」）
- 更多语言的 README
- 更好的 UI 设计
- 集成其他 AI 模型

---

## 📄 License

MIT License — 自由使用、修改和分发。

---

## 🙏 致谢

- 阿里云千问 API 提供 AI 能力
- 书境（BookSphere）项目启发

---

## 📮 联系

如有问题或建议，欢迎提 Issue：https://github.com/[你的用户名]/sage-ai-skill/issues
