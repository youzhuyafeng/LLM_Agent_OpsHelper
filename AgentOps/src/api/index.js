import axios from 'axios';

const api = axios.create({
  baseURL: '/api', // 通过 Vite 代理转发
  timeout: 30000,
});

export const getClusterStatus = () => api.get('/cluster/status').then(res => res.data);
export const getClusterAlerts = () => api.get('/cluster/alerts').then(res => res.data);

export const sendChatMessage = (history) =>
  api.post('/chat', { messages: history }).then(res => res.data);