FROM python:3.11-slim

LABEL org.opencontainers.image.name="sage-ai-skill" \
      org.opencontainers.image.description="Sage AI Reading Companion - Book Recommendation & Reading Assistant" \
      org.opencontainers.image.source="https://github.com/[your-username]/sage-ai-skill"

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONUNBUFFERED=1 \
    QWEN_API_KEY="" \
    QWEN_MODEL="qwen-plus" \
    PORT=8001

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY backend/requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端代码
COPY backend/ ./backend/

# 暴露端口
EXPOSE ${PORT}

# 启动命令
CMD ["sh", "-c", "cd backend && uvicorn sage:app --host 0.0.0.0 --port ${PORT} --reload"]
