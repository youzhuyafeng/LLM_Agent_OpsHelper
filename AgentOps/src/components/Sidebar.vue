<template>
  <div class="sidebar">
    <div class="sidebar-brand">
      <span class="logo">⚙️</span>
      <span>运维智能体</span>
    </div>
    <div class="sidebar-nav">
      <div
        v-for="item in navItems"
        :key="item.key"
        class="nav-item"
        :class="{ active: activeTab === item.key }"
        @click="$emit('update:activeTab', item.key)"
      >
        <span class="icon">{{ item.icon }}</span>
        <span>{{ item.label }}</span>
      </div>
    </div>
    <div class="sidebar-footer">v1.0 · DeepSeek V4</div>
  </div>
</template>

<script setup>
defineProps({
  activeTab: {
    type: String,
    required: true,
  },
});
defineEmits(['update:activeTab']);

const navItems = [
  { key: 'overview', icon: '📊', label: '集群概览' },
  { key: 'chat', icon: '💬', label: '对话模块' },
];
</script>

<style scoped>
/* 侧边栏样式已全局定义，此处无需重复，但可保留 scoped 覆盖 */
</style>