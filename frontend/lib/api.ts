import axios from 'axios';
import { ChatMessage, ChatResponse, Tool, ToolExecutionResult } from '@/types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const chatApi = {
  sendMessage: async (message: string, conversationHistory: ChatMessage[] = []): Promise<ChatResponse> => {
    const response = await api.post('/api/chat/message', {
      message,
      conversation_history: conversationHistory,
    });
    return response.data;
  },

  recommendTools: async (query: string): Promise<string[]> => {
    const response = await api.post('/api/chat/recommend-tools', null, {
      params: { query },
    });
    return response.data.recommended_tools;
  },
};

export const toolsApi = {
  getAll: async (category?: string): Promise<Tool[]> => {
    const response = await api.get('/api/tools/', {
      params: category ? { category } : {},
    });
    return response.data;
  },

  getById: async (toolId: string): Promise<Tool> => {
    const response = await api.get(`/api/tools/${toolId}`);
    return response.data;
  },

  execute: async (toolId: string, parameters: Record<string, any>): Promise<ToolExecutionResult> => {
    const response = await api.post('/api/tools/execute', {
      tool_id: toolId,
      parameters,
    });
    return response.data;
  },

  getCategories: async (): Promise<string[]> => {
    const response = await api.get('/api/tools/categories/list');
    return response.data.categories;
  },
};

export default api;
