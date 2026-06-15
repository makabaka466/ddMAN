# ddMAN Project Milestones

本文档用于持续记录项目阶段性成果。后续每次完成一个可验证的小阶段，都在此文档追加更新，而不是分散到多个临时记录中。

## M0: 项目初始化

### 阶段目标

建立清晰、可扩展、可持续维护的前后端工程骨架，并完成首批项目文档与仓库初始化准备。

### 当前状态

已完成（2026-06-15）

### 本阶段完成清单

- 明确项目启动设计与边界
- 建立单仓前后端分离结构
- 建立后端 `FastAPI` 基础工程
- 建立 `controller / service` 分层
- 提供 `/health` 与 `/api/v1/system/ping` 接口
- 建立前端轻量化应用壳
- 提供系统状态联调页
- 编写 `README.markdown`
- 建立里程碑文档持续更新机制
- 完成 Git 初始化
- 完成首个版本推送到 GitHub `main`

### 本阶段输出

- `backend/`
- `frontend/`
- `README.markdown`
- `docs/milestones/project-milestones.markdown`
- `docs/superpowers/specs/2026-06-15-ddman-project-bootstrap-design.md`
- `docs/superpowers/plans/2026-06-15-ddman-bootstrap.md`

### 当前待完成项

- 接入钉钉 Stream 基础消息链路
- 增加数据库连接与配置基座
- 补齐业务核心模块占位实现

### 下一阶段目标

`M1` 基础消息接收打通：

- 接入钉钉 Stream
- 接收消息并打印
- 打通最小 echo 回复链路

## 更新规则

后续每个阶段更新时保持以下格式：

- 阶段编号
- 阶段目标
- 当前状态
- 已完成清单
- 遗留问题
- 下一步计划
