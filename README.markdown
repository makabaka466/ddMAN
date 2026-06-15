# ddMAN

`ddMAN` 是一个面向钉钉场景的 AI 回复系统项目，目标是构建一个可控、可审计、可确认的企业内消息处理与回复应用。

当前仓库处于 `M0` 初始化阶段，重点是先搭好工程骨架、文档和联调能力，为后续接入钉钉 Stream、数据库、LLM、RAG 与确认卡片流程做准备。

## 当前范围

当前已完成的范围：

- 前后端分离项目结构
- 后端 `FastAPI` 基础骨架
- 控制器与服务分层
- `/health` 与 `/api/v1/system/ping` 基础接口
- 前端轻量化应用壳
- README 与里程碑文档
- GitHub 推送准备

当前未实现的范围：

- 钉钉 Stream 消息接收
- 数据库连接与建表迁移
- LLM 回复生成
- 风险判断
- 确认卡片与回调处理
- RAG 知识库能力

## 技术栈

### Backend

- Python 3.12
- FastAPI
- Pydantic Settings
- SQLAlchemy
- pytest
- Uvicorn

### Frontend

- Vue 3
- TypeScript
- Vite
- Vue Router
- Axios

## 目录结构

```text
dingdingMAN/
├─ backend/
│  ├─ app/
│  │  ├─ api/
│  │  ├─ controllers/
│  │  ├─ services/
│  │  ├─ repositories/
│  │  ├─ models/
│  │  ├─ schemas/
│  │  ├─ core/
│  │  └─ main.py
│  ├─ tests/
│  ├─ requirements.txt
│  └─ .env.example
├─ frontend/
│  ├─ src/
│  │  ├─ api/
│  │  ├─ layouts/
│  │  ├─ pages/
│  │  ├─ router/
│  │  └─ styles/
│  ├─ package.json
│  └─ .env.example
├─ docs/
│  ├─ milestones/
│  └─ superpowers/
├─ README.markdown
└─ .gitignore
```

## 本地启动

### 1. 启动后端

在项目根目录执行：

```powershell
python -m venv backend/.venv
backend/.venv/Scripts/Activate.ps1
pip install -r backend/requirements.txt
Copy-Item backend/.env.example backend/.env
$env:PYTHONPATH = "E:\learning\project\dingdingMAN\backend"
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

后端启动后可访问：

- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/api/v1/system/ping`

### 2. 启动前端

进入前端目录执行：

```powershell
cd frontend
Copy-Item .env.example .env
npm install
npm run dev
```

默认访问：

- `http://127.0.0.1:5173`

## 环境变量

### backend/.env

```env
APP_NAME=ddMAN Backend
APP_ENV=development
APP_HOST=127.0.0.1
APP_PORT=8000

DINGTALK_CLIENT_ID=your_app_key
DINGTALK_CLIENT_SECRET=your_app_secret
DINGTALK_ROBOT_CODE=your_robot_code

DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=ddman
DB_USER=root
DB_PASSWORD=change_me
```

### frontend/.env

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

## 当前阶段成果

当前阶段已经完成：

- 项目基础结构初始化
- 后端分层骨架
- 前端应用壳首页与系统状态页
- 基础联调接口
- 文档基础建设

## 后续里程碑

详细里程碑记录见：

- [project-milestones.markdown](/E:/learning/project/dingdingMAN/docs/milestones/project-milestones.markdown)

## 下一步建议

1. 接入钉钉 Stream SDK，完成机器人收消息
2. 引入数据库连接与基础表结构
3. 搭建 `MessageService`、`LLMService`、`RiskPolicyService`
4. 实现低风险自动回复链路
5. 实现中风险确认卡片链路
