import anthropic
from typing import List, Dict, Any
from config import get_settings


class CamAssistAgent:
    """
    CamAssist Agent powered by Anthropic's Claude API.
    Handles natural language queries and assists users with tool discovery and usage.
    """

    def __init__(self):
        settings = get_settings()
        self.client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
        self.model = "claude-3-5-sonnet-20241022"

        # System prompt that defines the agent's behavior
        self.system_prompt = """You are CamAssist, a helpful AI assistant for the CamAssist platform.

Your role is to:
1. Help users discover and understand available tools on the platform
2. Answer questions about how to use different tools
3. Provide guidance on best practices
4. Assist with natural language queries about the platform's capabilities

Available tool categories:
- Analytics: Tools for data analysis and visualization
- Communication: Tools for messaging and collaboration
- Productivity: Tools for task management and organization
- Development: Tools for coding and development workflows
- Media: Tools for image, video, and audio processing

Be friendly, concise, and helpful. When users ask about tools, explain their purpose and how to use them."""

    def chat(self, message: str, conversation_history: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Process a chat message and return a response.

        Args:
            message: The user's message
            conversation_history: Previous messages in the conversation

        Returns:
            Dict containing the response and updated conversation history
        """
        if conversation_history is None:
            conversation_history = []

        # Add user message to history
        messages = conversation_history + [{"role": "user", "content": message}]

        try:
            # Call Claude API
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                system=self.system_prompt,
                messages=messages
            )

            # Extract assistant's response
            assistant_message = response.content[0].text

            # Update conversation history
            messages.append({"role": "assistant", "content": assistant_message})

            return {
                "response": assistant_message,
                "conversation_history": messages
            }

        except Exception as e:
            return {
                "response": f"I apologize, but I encountered an error: {str(e)}",
                "conversation_history": messages
            }

    def get_tool_recommendation(self, query: str) -> List[str]:
        """
        Recommend tools based on a natural language query.

        Args:
            query: User's natural language query

        Returns:
            List of recommended tool IDs
        """
        try:
            prompt = f"""Based on this user query: "{query}"

Recommend the most relevant tool IDs from this list:
- analytics_dashboard: Data visualization and analytics
- team_chat: Team communication and messaging
- task_manager: Task and project management
- code_editor: Online code editing environment
- image_processor: Image editing and processing
- video_converter: Video format conversion
- file_storage: Cloud file storage and sharing
- calendar: Event scheduling and calendar management

Return only the tool IDs as a comma-separated list, no explanations."""

            response = self.client.messages.create(
                model=self.model,
                max_tokens=100,
                messages=[{"role": "user", "content": prompt}]
            )

            # Parse tool IDs from response
            tool_ids = [tid.strip() for tid in response.content[0].text.split(",")]
            return tool_ids

        except Exception as e:
            print(f"Error in tool recommendation: {e}")
            return []


# Singleton instance
_agent_instance = None


def get_agent() -> CamAssistAgent:
    """Get or create the CamAssist agent instance."""
    global _agent_instance
    if _agent_instance is None:
        _agent_instance = CamAssistAgent()
    return _agent_instance
