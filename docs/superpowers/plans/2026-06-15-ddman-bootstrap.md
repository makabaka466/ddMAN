# ddMAN Bootstrap Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 搭建一个前后端分离、分层清晰、可直接推送到 GitHub 的 ddMAN 项目骨架，并补齐 README 与里程碑文档。

**Architecture:** 使用单仓模式，根目录下拆分 `backend/` 与 `frontend/`。后端采用 FastAPI 分层结构，前端采用 Vue 3 + Vite 轻量应用壳。通过最小健康检查链路验证前后端联通，后续业务能力在此基础上迭代。

**Tech Stack:** Python 3.12, FastAPI, Uvicorn, Pydantic Settings, SQLAlchemy, pytest, Vue 3, TypeScript, Vite, Vue Router, Axios, Git

---

### Task 1: 创建仓库目录与基础忽略规则

**Files:**
- Create: `E:/learning/project/dingdingMAN/.gitignore`
- Create: `E:/learning/project/dingdingMAN/backend/`
- Create: `E:/learning/project/dingdingMAN/frontend/`
- Create: `E:/learning/project/dingdingMAN/docs/milestones/`

- [ ] **Step 1: 创建基础目录**

Run: `New-Item -ItemType Directory -Force backend, frontend, docs\milestones`
Expected: 创建目录成功，无报错

- [ ] **Step 2: 写入忽略规则**

```gitignore
# OS / editor
.DS_Store
Thumbs.db
.idea/
.vscode/

# Python
__pycache__/
*.py[cod]
.pytest_cache/
.venv/
backend/.venv/

# Node
node_modules/
frontend/dist/

# Env
.env
backend/.env
frontend/.env

# Build / logs
dist/
coverage/
*.log
```

- [ ] **Step 3: 验证目录结构**

Run: `Get-ChildItem -Force`
Expected: 能看到 `backend`、`frontend`、`docs`

### Task 2: 搭建后端骨架

**Files:**
- Create: `E:/learning/project/dingdingMAN/backend/app/__init__.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/main.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/api/__init__.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/api/router.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/controllers/__init__.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/controllers/health_controller.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/services/__init__.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/services/health_service.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/repositories/__init__.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/models/__init__.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/schemas/__init__.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/schemas/response.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/core/__init__.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/core/config.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/core/logging.py`
- Create: `E:/learning/project/dingdingMAN/backend/tests/test_health.py`
- Create: `E:/learning/project/dingdingMAN/backend/requirements.txt`
- Create: `E:/learning/project/dingdingMAN/backend/.env.example`

- [ ] **Step 1: 写后端健康检查失败测试**

```python
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["status"] == "ok"
```

- [ ] **Step 2: 运行测试确认 RED**

Run: `pytest backend/tests/test_health.py -q`
Expected: FAIL，提示 `ModuleNotFoundError` 或 `app.main` 不存在

- [ ] **Step 3: 实现最小后端骨架**

```python
# backend/app/main.py
from fastapi import FastAPI

from app.api.router import api_router

app = FastAPI(title="ddMAN Backend", version="0.1.0")
app.include_router(api_router)
```

```python
# backend/app/api/router.py
from fastapi import APIRouter

from app.controllers.health_controller import router as health_router

api_router = APIRouter()
api_router.include_router(health_router)
```

```python
# backend/app/controllers/health_controller.py
from fastapi import APIRouter

from app.services.health_service import get_health_status

router = APIRouter()


@router.get("/health")
def health_check() -> dict:
    return {"success": True, "message": "Service is healthy.", "data": get_health_status()}
```

```python
# backend/app/services/health_service.py
def get_health_status() -> dict:
    return {"status": "ok", "service": "backend"}
```

- [ ] **Step 4: 补全后端依赖与配置占位**

```text
fastapi==0.116.1
uvicorn[standard]==0.35.0
pydantic-settings==2.10.1
sqlalchemy==2.0.41
pytest==8.4.1
httpx==0.28.1
```

```env
APP_NAME=ddMAN Backend
APP_ENV=development
APP_HOST=127.0.0.1
APP_PORT=8000
```

- [ ] **Step 5: 运行测试确认 GREEN**

Run: `python -m pytest backend/tests/test_health.py -q`
Expected: PASS

### Task 3: 补齐后端分层与统一响应结构

**Files:**
- Modify: `E:/learning/project/dingdingMAN/backend/app/controllers/health_controller.py`
- Modify: `E:/learning/project/dingdingMAN/backend/app/services/health_service.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/controllers/system_controller.py`
- Create: `E:/learning/project/dingdingMAN/backend/app/services/system_service.py`
- Modify: `E:/learning/project/dingdingMAN/backend/app/api/router.py`
- Create: `E:/learning/project/dingdingMAN/backend/tests/test_system_ping.py`

- [ ] **Step 1: 写系统 ping 失败测试**

```python
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_system_ping_returns_project_metadata() -> None:
    response = client.get("/api/v1/system/ping")

    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["module"] == "system"
```

- [ ] **Step 2: 运行测试确认 RED**

Run: `python -m pytest backend/tests/test_system_ping.py -q`
Expected: FAIL，提示 404

- [ ] **Step 3: 实现系统控制器与服务**

```python
# backend/app/controllers/system_controller.py
from fastapi import APIRouter

from app.services.system_service import get_ping_payload

router = APIRouter(prefix="/api/v1/system", tags=["system"])


@router.get("/ping")
def ping() -> dict:
    return {"success": True, "message": "System module is reachable.", "data": get_ping_payload()}
```

```python
# backend/app/services/system_service.py
def get_ping_payload() -> dict:
    return {"module": "system", "status": "ready"}
```

- [ ] **Step 4: 注册新路由并回归测试**

Run: `python -m pytest backend/tests -q`
Expected: PASS

### Task 4: 搭建前端轻量应用骨架

**Files:**
- Create: `E:/learning/project/dingdingMAN/frontend/package.json`
- Create: `E:/learning/project/dingdingMAN/frontend/tsconfig.json`
- Create: `E:/learning/project/dingdingMAN/frontend/tsconfig.node.json`
- Create: `E:/learning/project/dingdingMAN/frontend/vite.config.ts`
- Create: `E:/learning/project/dingdingMAN/frontend/index.html`
- Create: `E:/learning/project/dingdingMAN/frontend/src/main.ts`
- Create: `E:/learning/project/dingdingMAN/frontend/src/App.vue`
- Create: `E:/learning/project/dingdingMAN/frontend/src/router/index.ts`
- Create: `E:/learning/project/dingdingMAN/frontend/src/api/http.ts`
- Create: `E:/learning/project/dingdingMAN/frontend/src/api/system.ts`
- Create: `E:/learning/project/dingdingMAN/frontend/src/layouts/AppShell.vue`
- Create: `E:/learning/project/dingdingMAN/frontend/src/pages/HomePage.vue`
- Create: `E:/learning/project/dingdingMAN/frontend/src/pages/SystemStatusPage.vue`
- Create: `E:/learning/project/dingdingMAN/frontend/src/styles/main.css`
- Create: `E:/learning/project/dingdingMAN/frontend/.env.example`

- [ ] **Step 1: 写前端 package 配置**

```json
{
  "name": "ddman-frontend",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vue-tsc --noEmit && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "axios": "^1.11.0",
    "vue": "^3.5.18",
    "vue-router": "^4.5.1"
  },
  "devDependencies": {
    "@vitejs/plugin-vue": "^6.0.1",
    "typescript": "^5.8.3",
    "vite": "^7.0.6",
    "vue-tsc": "^3.0.4"
  }
}
```

- [ ] **Step 2: 实现轻量应用结构**

页面要求：
- 首页显示项目定位与当前阶段
- 状态页调用后端 `/health` 与 `/api/v1/system/ping`
- 视觉简洁，少组件，偏应用壳而不是营销页

- [ ] **Step 3: 安装依赖并执行构建**

Run: `npm install`
Run: `npm run build`
Working directory: `E:/learning/project/dingdingMAN/frontend`
Expected: 构建成功，输出 `dist/`

### Task 5: 补齐 README 与里程碑文档

**Files:**
- Create: `E:/learning/project/dingdingMAN/README.markdown`
- Create: `E:/learning/project/dingdingMAN/docs/milestones/project-milestones.markdown`

- [ ] **Step 1: 编写 README**

README 必须包含：
- 项目背景
- 当前 MVP 范围
- 技术栈
- 目录结构
- 本地启动命令
- 环境变量说明
- 当前已完成内容
- 后续里程碑链接

- [ ] **Step 2: 编写里程碑文档**

里程碑文档必须记录：
- `M0` 项目初始化
- 当前完成状态
- 本次完成清单
- 下阶段目标
- 更新规则：后续阶段性成果持续补充

### Task 6: 初始化 Git 并推送到 GitHub

**Files:**
- Modify: `E:/learning/project/dingdingMAN/.git/`

- [ ] **Step 1: 初始化仓库**

Run: `git init`
Expected: 当前目录成为 Git 仓库

- [ ] **Step 2: 添加远端**

Run: `git remote add origin https://github.com/makabaka466/ddMAN.git`
Expected: `git remote -v` 显示 origin

- [ ] **Step 3: 首次提交**

Run: `git add .`
Run: `git commit -m "feat: bootstrap ddMAN project structure"`
Expected: 提交成功

- [ ] **Step 4: 推送远端**

Run: `git branch -M main`
Run: `git push -u origin main`
Expected: 远端仓库出现首个提交

### Task 7: 最终验证

**Files:**
- Test: `E:/learning/project/dingdingMAN/backend/tests/test_health.py`
- Test: `E:/learning/project/dingdingMAN/backend/tests/test_system_ping.py`

- [ ] **Step 1: 运行后端测试**

Run: `python -m pytest backend/tests -q`
Expected: PASS

- [ ] **Step 2: 运行前端构建**

Run: `npm run build`
Working directory: `E:/learning/project/dingdingMAN/frontend`
Expected: PASS

- [ ] **Step 3: 检查 Git 状态**

Run: `git status --short`
Expected: 工作区干净
