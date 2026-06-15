# ddMAN Project Bootstrap Design

## Overview

本次工作目标是为 `ddMAN` 搭建第一版可持续迭代的工程骨架，满足以下要求：

- 前后端分离
- 控制器与服务分离
- 目录结构清晰
- 代码中保留适量注释，方便后续扩展
- 前端界面轻量化、简洁，并以“应用”形态组织，而不是临时页面集合
- 为后续接入钉钉 Stream、数据库、LLM、确认卡片流程预留扩展点
- 同步补齐 `README.markdown` 与里程碑文档，后续阶段性成果持续更新
- 初始化 Git 并连接到 GitHub 仓库 `makabaka466/ddMAN`

本阶段只搭框架，不实现完整业务链路。

## Goals

第一阶段交付包括：

- 单仓项目结构初始化
- 后端 FastAPI 工程骨架
- 前端轻量化应用骨架
- 基础联调链路
- 项目说明文档
- 里程碑文档
- GitHub 远端接入与首次推送

本阶段不包括：

- 真实钉钉 Stream 消息接收
- 数据库表结构落地与迁移
- LLM 接口调用
- RAG 检索
- 确认卡片与回调逻辑

## Recommended Approach

### Option 1: 单仓前后端分离

在同一个仓库内使用 `backend/` 与 `frontend/` 分别承载后端和前端，并统一维护 `docs/`。

优点：

- 结构直观，适合当前从 0 到 1 的阶段
- 文档、前端、后端、部署文件统一管理
- 便于一次性初始化并推送到空仓库
- 后续扩展成 Docker Compose 或 CI/CD 时更方便

缺点：

- 随项目变大，仓库内容会变多

### Option 2: 多仓拆分

前后端分别独立仓库。

优点：

- 边界更强
- 前后端发布节奏可完全独立

缺点：

- 当前阶段维护成本偏高
- 不利于快速起步

### Option 3: 仅后端先行

先只建立后端，前端后补。

优点：

- 启动最快

缺点：

- 与“前后端分离、前端应用化”的目标不一致
- 后续仍要补一次前端初始化与文档重构

### Recommendation

采用 Option 1：单仓前后端分离。

## Architecture

### Repository Layout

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
│  │  ├─ components/
│  │  ├─ layouts/
│  │  ├─ pages/
│  │  ├─ router/
│  │  ├─ styles/
│  │  ├─ App.vue
│  │  └─ main.ts
│  ├─ public/
│  ├─ package.json
│  └─ vite.config.ts
├─ docs/
│  ├─ milestones/
│  └─ superpowers/
│     └─ specs/
├─ .gitignore
├─ README.markdown
└─ milestone.markdown
```

### Backend Layering

- `api/`: 路由注册与版本入口
- `controllers/`: 处理请求参数、响应组装、调用 service
- `services/`: 编排业务流程，后续承接钉钉、LLM、RAG 等核心逻辑
- `repositories/`: 数据访问边界
- `models/`: ORM 模型
- `schemas/`: 请求/响应 DTO
- `core/`: 配置、日志、数据库、通用异常

后端会先提供：

- `/health` 健康检查
- `/api/v1/system/ping` 基础接口

### Frontend App Shape

前端不做复杂后台模板，而是做成轻量化应用壳：

- 一个简洁主布局
- 一个首页仪表页
- 一个系统状态页或占位页
- 一个统一 API 调用层

设计原则：

- 页面轻量
- 风格简洁
- 组件尽量少而清晰
- 为后续“确认卡片页 / 管理页 / 配置页”预留路由

推荐使用：

- `Vue 3`
- `TypeScript`
- `Vite`
- `Vue Router`
- `Axios`

这样既轻量，也足够支撑后续应用化扩展。

## Data Flow

本阶段只打通最小链路：

1. 前端请求后端健康检查接口
2. 后端返回统一格式响应
3. 前端展示应用运行状态

该链路用于验证：

- 前后端分离结构可运行
- 前后端联通正常
- 后续业务能力可在此基础上叠加

## Documentation Plan

### README.markdown

README 将覆盖：

- 项目简介
- 当前目标与范围
- 技术栈
- 目录结构
- 本地启动方式
- 环境变量说明
- 当前进度说明
- 后续规划

### Milestone Document

里程碑文档采用“持续更新”模式，记录：

- 阶段目标
- 已完成内容
- 当前状态
- 下一步计划
- 关键决策

每次有阶段性成果时直接更新文档，而不是新建大量零散记录。

## Git & GitHub Plan

初始化完成后将：

1. 在本地初始化 Git 仓库
2. 添加 `.gitignore`
3. 完成首批脚手架文件提交
4. 关联远端仓库 `https://github.com/makabaka466/ddMAN.git`
5. 推送默认分支到远端

## Error Handling

本阶段先建立基础约定：

- 后端统一响应结构
- 后端基础异常处理中间件或异常处理器
- 前端统一 API 错误提示封装

不提前设计复杂错误体系，保持 YAGNI。

## Testing Strategy

本阶段采用最小必要测试：

- 后端：为健康检查与基础接口添加 pytest 测试
- 前端：先不引入复杂测试体系，只确保能构建、能启动、能请求后端

这样能兼顾 TDD 要求与当前“先搭框架”的目标。

## Implementation Boundaries

当前实现边界如下：

- 做：项目骨架、基础接口、基础页面、文档、GitHub 推送
- 不做：钉钉、数据库真实落地、LLM、RAG、卡片工作流

## Success Criteria

当以下条件满足时，视为本阶段完成：

- 本地目录结构清晰
- 后端可启动并返回健康检查结果
- 前端可启动并展示应用壳与后端联通状态
- `README.markdown` 完整可读
- 里程碑文档已创建并记录当前阶段成果
- 项目已推送到指定 GitHub 仓库
