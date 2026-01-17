# CamAssist Frontend

Next.js 14 and React frontend for the CamAssist platform.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Configure environment:
```bash
cp .env.example .env.local
```

Edit `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

3. Run development server:
```bash
npm run dev
```

Visit http://localhost:3000

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm start` - Start production server
- `npm run lint` - Run ESLint

## Project Structure

```
frontend/
├── app/
│   ├── layout.tsx      # Root layout
│   ├── page.tsx        # Main page
│   └── globals.css     # Global styles
├── components/
│   ├── Chatbot.tsx     # AI chatbot component
│   └── ToolList.tsx    # Tool directory component
├── lib/
│   └── api.ts          # API client utilities
└── types/
    └── index.ts        # TypeScript type definitions
```

## Components

### Chatbot Component

Interactive AI chatbot that:
- Maintains conversation history
- Sends messages to backend
- Displays typing indicators
- Auto-scrolls to latest messages

### ToolList Component

Tool directory that:
- Displays available tools
- Filters by category
- Searches by name/description
- Switches between grid and list views

## Styling

The project uses Tailwind CSS for styling. Configuration is in:
- `tailwind.config.js` - Tailwind configuration
- `postcss.config.js` - PostCSS configuration
- `app/globals.css` - Global styles and Tailwind imports

## API Integration

The `lib/api.ts` file provides functions to interact with the backend:

```typescript
import { chatApi, toolsApi } from '@/lib/api';

// Send chat message
const response = await chatApi.sendMessage(message, history);

// Get all tools
const tools = await toolsApi.getAll();

// Get tools by category
const analyticsTools = await toolsApi.getAll('Analytics');
```

## TypeScript Types

Type definitions in `types/index.ts`:
- `ChatMessage`: Chat message structure
- `Tool`: Tool object structure
- `ChatResponse`: API response structure

## Building for Production

```bash
npm run build
npm start
```

## Deployment

### Vercel (Recommended)

1. Push to GitHub
2. Import project in Vercel
3. Add environment variables
4. Deploy

### Docker

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
CMD ["npm", "start"]
```

## Environment Variables

- `NEXT_PUBLIC_API_URL`: Backend API URL (required)

All environment variables prefixed with `NEXT_PUBLIC_` are exposed to the browser.
