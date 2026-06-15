<template>
  <div class="app-shell">
    <aside class="app-sidebar">
      <div class="brand-block">
        <p class="brand-tag">DingTalk AI Assistant</p>
        <h1>ddMAN</h1>
        <p class="brand-copy">轻量化应用骨架，服务于后续钉钉 AI 回复工作流。</p>
      </div>

      <nav class="nav-links">
        <RouterLink to="/">概览</RouterLink>
        <RouterLink to="/system">系统状态</RouterLink>
      </nav>
    </aside>

    <main class="app-content">
      <RouterView />
    </main>
  </div>
</template>

<script setup lang="ts">
import { RouterLink, RouterView } from "vue-router";
</script>
