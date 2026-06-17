<template>
  <div>
    <!-- 统计卡片 -->
    <div class="overview-grid">
      <div class="stat-card">
        <div class="label">🖥️ 节点数</div>
        <div class="value">{{ clusterStatus.nodes }} <span class="sub">个</span></div>
      </div>
      <div class="stat-card">
        <div class="label">📦 Pod 总数</div>
        <div class="value">{{ clusterStatus.pods }} <span class="sub">个</span></div>
      </div>
      <div class="stat-card">
        <div class="label">✅ 运行中 Pod</div>
        <div class="value green">{{ clusterStatus.runningPods }} <span class="sub">个</span></div>
      </div>
      <div class="stat-card">
        <div class="label">📈 CPU 使用率</div>
        <div class="value blue">{{ clusterStatus.cpuUsage.toFixed(1) }}%</div>
      </div>
      <div class="stat-card">
        <div class="label">📈 内存使用率</div>
        <div class="value blue">{{ clusterStatus.memUsage.toFixed(1) }}%</div>
      </div>
      <div class="stat-card">
        <div class="label">🚨 告警数</div>
        <div class="value" :class="alerts.length > 0 ? 'red' : 'green'">
          {{ alerts.length }}
          <span class="sub">{{ alerts.length > 0 ? '需关注' : '正常' }}</span>
        </div>
      </div>
    </div>

    <!-- 告警列表 -->
    <div style="margin-bottom: 28px;">
      <div class="section-title">
        🚨 告警列表
        <span class="badge">{{ alerts.length }} 条</span>
      </div>
      <div class="alert-list">
        <div v-if="alerts.length === 0" class="empty-state">✅ 当前无告警，集群运行正常</div>
        <div v-for="(alert, idx) in alerts" :key="idx" class="alert-item">
          <div style="display: flex; align-items: center; gap: 12px;">
            <span class="severity" :class="severityClass(alert.severity)">{{ severityLabel(alert.severity) }}</span>
            <span>{{ alert.message }}</span>
          </div>
          <span class="time">{{ formatTime(alert.timestamp) }}</span>
        </div>
      </div>
    </div>

    <!-- Pod 列表（示例） -->
    <div>
      <div class="section-title">
        📦 Pod 状态
        <span class="badge">最近 5 个</span>
      </div>
      <div class="pod-list">
        <div v-if="loading" class="empty-state">⏳ 加载中...</div>
        <div v-else class="empty-state">💡 点击「对话模块」可查询详细 Pod 日志</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { getClusterStatus, getClusterAlerts } from '../api';
import { formatTime, severityLabel, severityClass } from '../utils/helpers';

const clusterStatus = ref({ nodes: 0, pods: 0, runningPods: 0, cpuUsage: 0, memUsage: 0 });
const alerts = ref([]);
const loading = ref(false);
let useMock = false;

const refreshOverview = async () => {
  loading.value = true;
  try {
    const [statusRes, alertsRes] = await Promise.all([
      getClusterStatus(),
      getClusterAlerts(),
    ]);
    clusterStatus.value = statusRes;
    alerts.value = alertsRes.alerts || [];
    useMock = false;
  } catch (err) {
    console.warn('后端 API 不可用，使用模拟数据', err);
    useMock = true;
    clusterStatus.value = {
      nodes: 3,
      pods: 12,
      runningPods: 10,
      cpuUsage: 34.2,
      memUsage: 56.7,
    };
    alerts.value = [
      { severity: 'warning', message: 'Pod "frontend-7d9f8" 重启次数过多', timestamp: Date.now() - 120000 },
      { severity: 'info', message: '节点 "minikube" 磁盘使用率 78%', timestamp: Date.now() - 300000 },
    ];
  } finally {
    loading.value = false;
  }
};

// 暴露刷新方法给父组件
defineExpose({ refreshOverview });

onMounted(() => {
  refreshOverview();
});
</script>

<style scoped>
/* 概览组件特定样式（大多数已在全局） */
</style>