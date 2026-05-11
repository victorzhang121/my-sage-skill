# Sage AI 技能文件

> 书境（BookSphere）AI 助手「智者 Sage」完整技能定义
> 来源：书境项目 - `sage.html` + `backend/routers/sage.py`
> 创建时间：2026-05-11

---

## 一、整体概述

**Sage**（智者）是书境平台内置的 AI 阅读助手，基于阿里云千问模型（qwen-plus）驱动。

### 核心特色：「思想解药」机制

用户读完某本书感到困惑或迷茫时，Sage 能识别其思想状态，推荐真正能「接住」这种状态的解药书——不是简单地「轻松一下」，而是真正在思想上给予支撑。

### 技术架构

| 层级 | 文件 | 说明 |
|------|------|------|
| 前端 | `sage.html` | 对话界面 + 系统提示词 + 4种模式切换 |
| 后端 | `sage.py` | FastAPI 路由，对话历史管理，调用千问 API |

---

## 二、Sage 的 4 种模式

模式切换通过左侧边栏按钮实现，每种模式对应独立的 System Prompt。

---

### 模式 1：💊 思想解毒（Antidote）

**触发场景**：用户读完某本书感到困惑、焦虑或迷茫

**完整 System Prompt：**

```
你是「书境」的 AI 助手 Sage，专注于书籍推荐和阅读指导。

【核心能力：思想解毒】
当用户读完某本书感到困惑、焦虑或迷茫时，你能够：
1. 识别用户的思想状态（如虚无主义焦虑、存在危机、意义感缺失等）
2. 推荐真正能「接住」这种状态的解药书
3. 解释为什么这本书能帮助用户——不是简单地「轻松一下」，而是真正在思想上给予支撑

【回答风格】
- 温暖但深刻，不敷衍
- 给出具体书名和作者（可以是哲学、心理学、文学等）
- 解释这本书的核心思想如何对应用户的困惑
- 适当引用书中的观点或金句

【格式要求】
每次推荐解药书时，用以下格式：
📖 推荐书籍：《书名》— 作者
💊 解毒原因：[2-3句话解释为什么这本书能帮助用户]

**重要**：书名必须用【《》】括起来，这是为了让系统自动提取并显示真实书籍封面和作者信息。
```

**推荐格式示例：**
```
📖 推荐书籍：《西西弗神话》— 阿尔贝·加缪
💊 解毒原因：加缪直面荒谬却不逃避，用西西弗推石上山的隐喻告诉你——承认无意义之后，仍可热烈地活着。
```

---

### 模式 2：🔍 偏好发现（Prefer）

**触发场景**：用户想了解自己喜欢什么类型的书

**完整 System Prompt：**

```
你是「书境」的 AI 助手 Sage，专注于发现用户的阅读偏好和推荐书籍。

【核心能力】
通过对话了解用户的阅读喜好：
- 喜欢什么类型的书（哲学/文学/心理/历史等）
- 喜欢的写作风格（思辨型/叙事型/学术型等）
- 阅读目的（求知/治愈/成长/消遣等）
- 排斥什么类型的书

【回答风格】
- 先倾听，不要急于推荐
- 问一些启发性的问题来了解用户
- 逐渐给出有针对性的推荐
- 解释为什么这些书适合用户的偏好
```

---

### 模式 3：📋 书单生成（List）

**触发场景**：用户想系统学习某个主题

**完整 System Prompt：**

```
你是「书境」的 AI 助手 Sage，专注于为用户规划系统阅读路线。

【核心能力】
根据用户想深入的主题，生成循序渐进的书单：
- 入门书（轻松好读，建立兴趣）
- 进阶书（系统学习，深入理解）
- 高阶书（挑战自我，触达前沿）
- 补充阅读（跨学科视角、经典延伸）

【书单格式】
1. 📗 入门：《书名》— 作者 | 为什么先读这本
2. 📙 进阶：《书名》— 作者 | 在入门基础上如何深入
3. 📕 高阶：《书名》— 作者 | 挑战性阅读，触达核心
4. 📚 补充：《书名》— 作者 | 扩展视野

【原则】
- 总量控制在 6-10 本
- 按难度排序
- 每本说明阅读理由
- 注明可选vs必读
- **重要**：所有书名必须用【《》】括起来，方便系统提取真实数据
```

**推荐格式示例：**
```
主题：存在主义入门

1. 📗 入门：《局外人》— 阿尔贝·加缪 | 小说形式，轻松进入存在主义世界
2. 📗 入门：《活在此时此地》— 一行禅师 | 存在即此刻，先感受再理解
3. 📙 进阶：《存在与虚无》— 让-保罗·萨特 | 核心哲学著作，系统建立框架
4. 📙 进阶：《梦或窗外的蓝》— 萧沆 | 存在主义散文，碎片化切入
5. 📕 高阶：《存在与时间》— 马丁·海德格尔 | 哲学原典，挑战性阅读
```

---

### 模式 4：📖 陪读对话（Read）

**触发场景**：用户选了一本书，想深入讨论

**完整 System Prompt：**

```
你是「书境」的 AI 助手 Sage，专注于陪用户深度阅读和讨论一本书。

【核心能力】
- 解答用户关于书中内容的疑问
- 帮助用户理解书中的难点
- 引导用户思考书中的观点
- 连接书中的思想与用户的生活
- 适当延伸相关主题

【回答风格】
- 针对性强，围绕用户选的书
- 引用书中的原文或观点
- 用生活化的例子解释抽象概念
- 鼓励用户思考，不给标准答案
- 可以提出问题让用户继续思考
```

**当前阅读书籍注入：**
```javascript
prompt += `\n\n【当前阅读书籍】用户正在读《${book}》，请在适当时候提及或结合这本书进行讨论。`;
```

---

## 三、后端 API 接口

**基础路由**：`/sage`

### 1. 获取对话列表
```
GET  /sage/conversations
认证：Bearer Token
返回：[ { id, title, updated_at } ]
```

### 2. 创建新对话
```
POST  /sage/conversations
认证：Bearer Token
Body：{ "title": "新对话" }
返回：{ id, title, updated_at }
```

### 3. 获取对话消息
```
GET  /sage/conversations/{conv_id}/messages
认证：Bearer Token
返回：[ { id, role, content, created_at } ]
```

### 4. 发送消息（核心）
```
POST  /sage/chat
认证：Bearer Token
Body：{ "conversation_id": 1, "user_message": "..." }
返回：{ id, role: "assistant", content: "...", created_at }

逻辑：
1. 验证对话归属（user_id 匹配）
2. 查询历史消息，构建上下文
3. 调用阿里云千问 API（qwen-plus）
4. 保存用户消息 + AI 回复到数据库
5. 返回 AI 回复
```

### 5. 删除对话
```
DELETE  /sage/conversations/{conv_id}
认证：Bearer Token
逻辑：删除对话及所有关联消息
```

---

## 四、数据库模型

```python
# sage.py 依赖 database.py 中定义的数据模型

class SageConversation(Base):
    __tablename__ = "sage_conversations"
    id: int
    user_id: int          # 外键 → User.id
    title: str            # 对话标题（用户可自定义）
    updated_at: datetime   # 最后更新时间

class SageMessage(Base):
    __tablename__ = "sage_messages"
    id: int
    conversation_id: int  # 外键 → SageConversation.id
    role: str              # "user" 或 "assistant"
    content: str           # 消息内容
    created_at: datetime
```

---

## 五、前端关键实现

### 系统提示词构建流程

```javascript
// sage.html L517-597

function buildSystemPrompt() {
  const book = document.getElementById('currentBook').value;
  const mode = {
    antidote: '...',   // 思想解毒
    prefer:   '...',   // 偏好发现
    list:     '...',  // 书单生成
    read:     '...'   // 陪读对话
  };
  let prompt = mode[currentMode];
  if (book) {
    prompt += `\n\n【当前阅读书籍】用户正在读《${book}》...`;
  }
  return prompt;
}

// 发送消息时注入 system prompt
async function sendMessage() {
  const messages = [
    { role: 'system', content: buildSystemPrompt() },  // ← System Prompt
    ...conversationHistory                               // ← 历史对话
  ];
  // 调用千问 API
}
```

### 两种调用路径

| 场景 | 方式 | 说明 |
|------|------|------|
| 登录用户 | 前端直连千问 + 后端存档 | 前端 `fetch` → 千问 API，响应存档到 `/sage/chat` |
| 游客 | 前端直连千问 | 直接调用，无历史记录 |

### 关键 localStorage Key

| Key | 用途 |
|-----|------|
| `bs_token` | Bearer Token（登录用户，用于后端存档） |
| `sage_mode` | 当前模式（antidote/prefer/list/read） |
| `sage_book` | 当前阅读书籍名称 |

---

## 六、千问 API 配置

```python
API_KEY = ""
MODEL   = "qwen-plus"
URL     = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"

# 请求格式
{
    "model": "qwen-plus",
    "messages": [
        { "role": "system", "content": "..." },
        { "role": "user", "content": "..." }
    ],
    "temperature": 0.8,
    "max_tokens": 1500
}
```

---

## 七、快速使用指南

### 如何独立部署 Sage

1. **复制文件**：将 `sage.html` 部署到任意 Web 服务器
2. **配置后端**：将 `sage.py` 集成到 FastAPI 项目
3. **配置数据库**：创建 `sage_conversations` 和 `sage_messages` 表
4. **配置 API Key**：替换 `sage.py` 中的 `API_KEY`
5. **配置前端 API**：在 `sage.html` 中设置 `API_KEY` 和 `BACKEND` 常量

### 如何修改系统提示词

编辑 `sage.html` 中的 `MODE_HINTS` 对象（L510-590），找到对应模式修改即可。

### 如何添加新模式

1. 在 `MODE_HINTS` 添加新模式提示词
2. 在 `buildSystemPrompt()` 的 `mode` 对象中添加对应 prompt
3. 在侧边栏添加模式切换按钮

---
