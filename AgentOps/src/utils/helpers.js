// 时间格式化
export const formatTime = (ts) => {
  if (!ts) return '-';
  const d = new Date(ts);
  return d.toLocaleString('zh-CN', { hour12: false });
};

// 告警严重程度标签
export const severityLabel = (sev) => {
  const map = { critical: '严重', warning: '警告', info: '信息' };
  return map[sev] || sev;
};

// 告警严重程度 CSS 类
export const severityClass = (sev) => {
  const map = { critical: 'critical', warning: 'warning', info: 'info' };
  return map[sev] || 'info';
};

// 模拟对话回复（当后端不可用时）
export const useMockChat = (userMessage, allMessages) => {
  const lower = userMessage.toLowerCase();
  let reply = '';
  let toolCalls = [];
  let toolResults = [];

  // 这里可以获取全局状态？但组件内 clusterStatus 无法直接获取，我们可以从 localStorage 或 props 传递。
  // 为了简单，我们返回固定模拟数据。
  if (lower.includes('状态') || lower.includes('集群') || lower.includes('概览')) {
    reply = '当前集群状态：节点数 3，Pod 总数 12，运行中 10，CPU 使用率 34.2%，内存使用率 56.7%。';
    toolCalls = [{ name: 'get_cluster_status' }];
    toolResults = [{ name: 'get_cluster_status', result: '{"nodes":3,"pods":12,"runningPods":10,"cpuUsage":34.2,"memUsage":56.7}' }];
  } else if (lower.includes('日志') || lower.includes('pod')) {
    reply = '已获取 Pod "frontend-7d9f8" 的最近日志：\n[2026-06-17 10:23:45] INFO  Started server on port 8080\n[2026-06-17 10:24:01] ERROR  Connection refused to database\n[2026-06-17 10:25:30] WARN  Retry attempt 3/5';
    toolCalls = [{ name: 'get_pod_logs', args: { pod: 'frontend-7d9f8', namespace: 'default' } }];
    toolResults = [{ name: 'get_pod_logs', result: '模拟日志内容（见上方）' }];
  } else if (lower.includes('prometheus') || lower.includes('指标') || lower.includes('监控')) {
    reply = 'Prometheus 最近 5 分钟 CPU 使用率：平均 34.2%，峰值 48.1%；内存使用率：平均 56.7%，峰值 62.3%。';
    toolCalls = [{ name: 'query_prometheus', args: { query: 'cpu_usage_avg' } }];
    toolResults = [{ name: 'query_prometheus', result: '{"cpu_avg":34.2,"mem_avg":56.7}' }];
  } else {
    reply = '我理解您的请求，但我需要更具体的信息。您可以询问集群状态、Pod 日志或 Prometheus 指标。';
  }

  return {
    role: 'assistant',
    content: reply,
    toolCalls,
    toolResults,
  };
};