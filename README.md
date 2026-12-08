# ResearchMate

AI Research & Knowledge Assistant —— 第一阶段：知识库管理 + 文档处理流水线 + 向量索引。

## 技术栈

- 后端：FastAPI + SQLAlchemy 2.x (async) + Alembic + PostgreSQL + Redis + Celery + Milvus + 自托管 bge-m3 向量化
- 前端：Vue 3 + TypeScript + Vite + Pinia + Element Plus（Task 6）

## 目录结构

```
backend/            后端（uv 管理依赖，Python 3.12）
  app/                应用代码（api / application / domain / infrastructure / core）
  alembic/            数据库迁移
  tests/              pytest 测试
docker-compose.yml   本地依赖服务编排
.env.example         环境变量示例
```

## 本地启动

前置：uv（会自动管理 Python 3.12）、Docker（用于 PostgreSQL / Redis）。

### 1. 安装依赖

```bash
cd backend
uv sync            # 自动创建 .venv 并从 uv.lock 精确安装
```

### 2. 准备配置

```bash
cp ../.env.example .env   # 按需修改（数据库、Milvus、Embedding 地址）
```

### 3. 启动依赖服务

```bash
docker compose up -d postgres redis
```

### 4. 运行 API

```bash
uv run uvicorn app.main:app --reload --port 8000
```

- 存活探针：`GET /api/v1/health/live`
- 就绪探针：`GET /api/v1/health/ready`
- API 文档：`/api/v1/docs`

### 5. 测试与质量检查

```bash
uv run python -m pytest
uv run ruff check app tests
uv run python -m mypy app
```

> **Windows Smart App Control（SAC）提示**：若本机开启了 SAC，pip 生成的未签名启动器
> （`pytest.exe`、`mypy.exe` 等）和 mypyc 编译的原生扩展会被拦截（`os error 4551`）。
> 纯 Python 工具改用 `uv run python -m <模块>` 可绕过；mypy 等编译型工具建议在 Docker/CI
> 中运行，或在系统设置里关闭 SAC。

### 6. 数据库迁移

```bash
uv run alembic upgrade head
```
