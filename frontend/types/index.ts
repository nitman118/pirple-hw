export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
}

export interface Tool {
  id: string;
  name: string;
  description: string;
  category: string;
  parameters?: Record<string, any>;
  icon?: string;
}

export interface ChatResponse {
  response: string;
  conversation_history: ChatMessage[];
}

export interface ToolExecutionResult {
  success: boolean;
  result: any;
  message?: string;
}
