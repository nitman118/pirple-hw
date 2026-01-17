# CamAssist Backend

FastAPI backend for the CamAssist platform with Anthropic Agent integration.

## Setup

1. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=your_api_key_here
FRONTEND_URL=http://localhost:3000
```

4. Run the server:
```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
backend/
├── main.py           # FastAPI application entry point
├── agent.py          # Anthropic Agent SDK integration
├── config.py         # Configuration and settings
├── models.py         # Pydantic data models
├── requirements.txt  # Python dependencies
└── routers/
    ├── chat.py       # Chat-related endpoints
    └── tools.py      # Tool management endpoints
```

## Configuration

The application uses `pydantic-settings` for configuration management. Settings are loaded from:
1. Environment variables
2. `.env` file

Available settings:
- `ANTHROPIC_API_KEY`: Your Anthropic API key (required)
- `FRONTEND_URL`: Frontend URL for CORS (default: http://localhost:3000)
- `APP_NAME`: Application name
- `DEBUG`: Debug mode (default: True)

## Agent Integration

The `CamAssistAgent` class in `agent.py` handles all interactions with Anthropic's Claude API:

- Uses Claude 3.5 Sonnet model
- Maintains conversation history
- Provides tool recommendations
- Custom system prompt for platform-specific behavior

## Adding New Endpoints

1. Create a new router in `routers/` directory
2. Define your endpoints using FastAPI decorators
3. Include the router in `main.py`:

```python
from routers import your_router
app.include_router(your_router.router)
```

## Testing

Run tests with pytest (add test files in a `tests/` directory):
```bash
pytest
```

## Production Deployment

For production, use a production-grade ASGI server:

```bash
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

Or use Docker:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```
