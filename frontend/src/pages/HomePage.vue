<template>
  <section class="page-section">
    <div class="panel hero-panel">
      <p class="eyebrow">Project Bootstrap</p>
      <h2>一个可控、可审计、可确认的钉钉 AI 回复系统</h2>
      <p class="lead">
        当前阶段聚焦于工程骨架、基础联调和可持续迭代能力，为后续接入钉钉 Stream、LLM、确认卡片和 RAG 做准备。
      </p>
    </div>

    <div class="stats-grid">
      <article class="panel">
        <span class="stat-label">架构模式</span>
        <strong>前后端分离</strong>
        <p>后端 `FastAPI`，前端 `Vue 3 + Vite`。</p>
      </article>
      <article class="panel">
        <span class="stat-label">后端分层</span>
        <strong>Controller / Service</strong>
        <p>为后续 Repository、Model、Schema 扩展留出位置。</p>
      </article>
      <article class="panel">
        <span class="stat-label">当前目标</span>
        <strong>M0 初始化</strong>
        <p>完成骨架、文档、验证与 GitHub 首次推送。</p>
      </article>
    </div>

    <div class="panel">
      <h3>下一步落点</h3>
      <ul class="clean-list">
        <li>接入钉钉 Stream 消息接收</li>
        <li>补充数据库连接与模型基座</li>
        <li>接入 LLMService 与风险策略服务</li>
        <li>实现确认卡片工作流</li>
      </ul>
    </div>
  </section>
</template>
