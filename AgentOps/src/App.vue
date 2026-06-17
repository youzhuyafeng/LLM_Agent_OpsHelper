<template>
  <Sidebar :activeTab="activeTab" @update:activeTab="activeTab = $event" />
  <div class="main-content">
    <div class="page-header">
      <span>{{ activeTab === 'overview' ? '📊 集群概览' : '💬 对话模块' }}</span>
      <span class="sub">{{ activeTab === 'overview' ? '实时监控集群状态' : '与智能体对话获取运维信息' }}</span>
    </div>
    <div class="page-body">
      <ClusterOverview v-if="activeTab === 'overview'" ref="overviewRef" />
      <Chat v-else ref="chatRef" />
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue';
import Sidebar from './components/Sidebar.vue';
import ClusterOverview from './components/ClusterOverview.vue';
import Chat from './components/Chat.vue';

const activeTab = ref('overview');
const overviewRef = ref(null);
const chatRef = ref(null);

watch(activeTab, (newVal) => {
  if (newVal === 'overview' && overviewRef.value) {
    overviewRef.value.refreshOverview();
  }
});
</script>

<style scoped>
/* 无需额外样式，全局已定义 */
</style>