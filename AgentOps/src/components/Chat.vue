<template>
  <div class="chat-container">
    <div class="chat-messages" ref="chatMessagesRef">
      <div v-if="messages.length === 0" class="empty-state" style="padding: 60px 20px;">
        💬 输入消息，开始与运维智能体对话<br />
        <span style="font-size: 13px; color: #b0b4ba;">可询问集群状态、Pod 日志、Prometheus 指标等</span>
      </div>
      <div v-for="(msg, idx) in messages" :key="idx" class="msg" :class="msg.role === 'user' ? 'user' : 'assistant'">
        {{ msg.content }}
        <div v-if="msg.toolCalls && msg.toolCalls.length > 0" class="tool-call">
          🔧 调用工具: {{ msg.toolCalls.map(t => t.name).join(', ') }}
        </div>
        <div v-if="msg.toolResults && msg.toolResults.length > 0" class="tool-result">
          <div v-for="(r, i) in msg.toolResults" :key="i">
            <strong>📥 {{ r.name }}</strong>
            <pre style="margin: 4px 0 0 0; white-space: pre-wrap;">{{ r.result }}</pre>
          </div>
        </div>
      </div>
      <div v-if="loading" class="msg assistant" style="opacity: 0.6;">
        <span class="status-dot loading" style="display: inline-block; margin-right: 8px;"></span>
        思考中...
      </div>
      <div ref="messagesEndRef"></div>
    </div>

    <div class="chat-input-area">
      <input
        v-model="inputMessage"
        @keydown.enter.prevent="sendMessage"
        placeholder="输入问题，如：查询集群状态、获取 Pod 日志..."
        :disabled="loading"
        ref="inputRef"
      />
      <button @click="sendMessage" :disabled="loading || !inputMessage.trim()">
        {{ loading ? '处理中...' : '发送' }}
      </button>
      <button class="btn-clear" @click="clearChat" :disabled="loading || messages.length === 0">
        清空
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick } from 'vue';
import { sendChatMessage } from '../api';
import { useMockChat } from '../utils/helpers'; // 模拟回复函数

const messages = ref([]);
const loading = ref(false);
const inputMessage = ref('');
const chatMessagesRef = ref(null);
const messagesEndRef = ref(null);
const inputRef = ref(null);

const scrollToBottom = () => {
  nextTick(() => {
    if (messagesEndRef.value) {
      messagesEndRef.value.scrollIntoView({ behavior: 'smooth' });
    }
  });
};

const sendMessage = async () => {
  const msg = inputMessage.value.trim();
  if (!msg || loading.value) return;
  inputMessage.value = '';
  messages.value.push({ role: 'user', content: msg });
  loading.value = true;
  scrollToBottom();

  try {
    const assistantMsg = await sendChatMessage(messages.value.slice(-20));
    messages.value.push(assistantMsg);
  } catch (err) {
    console.warn('对话 API 不可用，使用模拟响应', err);
    // 使用模拟回复（从 helpers 导入）
    const mockReply = useMockChat(msg, messages.value);
    messages.value.push(mockReply);
  } finally {
    loading.value = false;
    scrollToBottom();
    // 重新聚焦输入框
    nextTick(() => inputRef.value?.focus());
  }
};

const clearChat = () => {
  if (messages.value.length === 0 || loading.value) return;
  messages.value = [];
};

// 监听消息变化滚动
// 由于 sendMessage 中已滚动，不需要额外 watch
</script>

<style scoped>
/* 聊天组件样式已在全局 style.css 中定义，这里可以添加覆盖 */
</style>