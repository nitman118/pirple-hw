# CamAssist - AI-Powered Chatbot Platform

CamAssist is a modern web application that combines an interactive tool directory with an intelligent AI chatbot powered by Anthropic's Claude API. Users can explore and interact with various tools while getting assistance from the AI chatbot for natural language queries.

## Features

- **AI Chatbot**: Powered by Anthropic's Claude API (Agents SDK integration)
- **Tool Directory**: Browse and search through various tools organized by categories
- **Modern UI**: Built with Next.js 14, React, and Tailwind CSS
- **RESTful API**: FastAPI backend with clean architecture
- **Real-time Chat**: Conversational AI that helps users discover and use tools
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## Architecture

```
camassist/
├── backend/          # FastAPI backend
│   ├── main.py       # Main FastAPI application
│   ├── agent.py      # Anthropic Agent integration
│   ├── config.py     # Configuration settings
│   ├── models.py     # Pydantic models
│   └── routers/      # API route handlers
│       ├── chat.py   # Chat endpoints
│       └── tools.py  # Tools endpoints
│
└── frontend/         # Next.js frontend
    ├── app/          # Next.js app directory
    ├── components/   # React components
    │   ├── Chatbot.tsx
    │   └── ToolList.tsx
    ├── lib/          # Utility functions
    └── types/        # TypeScript types
```

## Quick Start

### Prerequisites

- Python 3.9+
- Node.js 18+
- Anthropic API key

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment and activate it:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file:
```bash
cp .env.example .env
```

5. Add your Anthropic API key to `.env`:
```
ANTHROPIC_API_KEY=your_api_key_here
FRONTEND_URL=http://localhost:3000
```

6. Run the server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env.local` file:
```bash
cp .env.example .env.local
```

4. Update the API URL in `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

5. Run the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## API Endpoints

### Chat Endpoints

- `POST /api/chat/message` - Send a message to the chatbot
- `POST /api/chat/recommend-tools` - Get tool recommendations based on query

### Tools Endpoints

- `GET /api/tools/` - Get all tools (optional category filter)
- `GET /api/tools/{tool_id}` - Get specific tool details
- `POST /api/tools/execute` - Execute a tool with parameters
- `GET /api/tools/categories/list` - Get all tool categories

## Technology Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **Anthropic SDK**: Claude API integration for AI capabilities
- **Pydantic**: Data validation and settings management
- **Uvicorn**: ASGI server

### Frontend
- **Next.js 14**: React framework with app router
- **React 18**: UI library
- **TypeScript**: Type-safe JavaScript
- **Tailwind CSS**: Utility-first CSS framework
- **Axios**: HTTP client
- **Lucide React**: Icon library

## Available Tools

The platform includes the following tool categories:

- **Analytics**: Data visualization and analytics dashboard
- **Communication**: Team chat and messaging
- **Productivity**: Task manager, file storage, calendar
- **Development**: Code editor and development tools
- **Media**: Image processor and video converter

## Development

### Adding New Tools

To add a new tool, update the `TOOLS` list in `backend/routers/tools.py`:

```python
Tool(
    id="new_tool_id",
    name="New Tool Name",
    description="Tool description",
    category="Category",
    icon="🔧",
    parameters={"param1": "string"}
)
```

### Customizing the Chatbot

Modify the system prompt in `backend/agent.py` to customize the chatbot's behavior and personality.

## Deployment

### Backend Deployment

The FastAPI backend can be deployed to any Python hosting platform:
- Heroku
- Railway
- Google Cloud Run
- AWS Lambda (with Mangum)

### Frontend Deployment

The Next.js frontend can be deployed to:
- Vercel (recommended)
- Netlify
- AWS Amplify
- Docker container

## License

MIT License

## Support

For issues and questions, please open an issue on the GitHub repository.

---

Built with by Anthropic's Claude API
