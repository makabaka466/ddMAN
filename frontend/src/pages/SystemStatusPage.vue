<template>
  <section class="page-section">
    <div class="panel header-panel">
      <div>
        <p class="eyebrow">System Status</p>
        <h2>基础联调状态</h2>
      </div>
      <button class="refresh-button" type="button" @click="loadStatus" :disabled="loading">
        {{ loading ? "检测中..." : "重新检测" }}
      </button>
    </div>

    <div class="status-grid">
      <article class="panel">
        <span class="stat-label">健康检查</span>
        <strong>{{ healthText }}</strong>
        <p>{{ healthMessage }}</p>
      </article>

      <article class="panel">
        <span class="stat-label">系统模块</span>
        <strong>{{ pingText }}</strong>
        <p>{{ pingMessage }}</p>
      </article>
    </div>

    <div class="panel">
      <h3>接口回包</h3>
      <pre class="response-block">{{ responsePreview }}</pre>
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from "vue";

import { fetchHealth, fetchSystemPing, type HealthPayload, type PingPayload } from "../api/system";

const loading = ref(false);
const error = ref("");
const health = ref<HealthPayload | null>(null);
const ping = ref<PingPayload | null>(null);

const healthText = computed(() => (health.value ? health.value.status : "未获取"));
const healthMessage = computed(() =>
  error.value
    ? error.value
    : health.value
      ? `服务节点：${health.value.service}`
      : "等待检测后显示结果。"
);

const pingText = computed(() => (ping.value ? ping.value.status : "未获取"));
const pingMessage = computed(() =>
  ping.value
    ? `${ping.value.appName} / ${ping.value.environment}`
    : "等待检测后显示结果。"
);

const responsePreview = computed(() =>
  JSON.stringify(
    {
      health: health.value,
      ping: ping.value,
      error: error.value || null
    },
    null,
    2
  )
);

async function loadStatus() {
  loading.value = true;
  error.value = "";

  try {
    const [healthResponse, pingResponse] = await Promise.all([fetchHealth(), fetchSystemPing()]);
    health.value = healthResponse.data;
    ping.value = pingResponse.data;
  } catch (requestError) {
    error.value = requestError instanceof Error ? requestError.message : "请求失败";
  } finally {
    loading.value = false;
  }
}

onMounted(() => {
  void loadStatus();
});
</script>
