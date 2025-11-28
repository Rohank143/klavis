# Google Gemini MCP Server

A Model Context Protocol (MCP) server for interacting with Google's Gemini AI models. Provides chat and multimodal capabilities through a standardized MCP interface.

## Features

- **Text chat**: Uses Gemini models for conversational AI
- **Multimodal support**: Supports text and images in conversations
- **Multiple models**: Configurable model selection (default: `gemini-2.0-flash-exp`)
- **Conversation context**: Maintains chat history with system/user/assistant messages
- **Dual transport**: Supports both SSE and StreamableHTTP
- **MCP compatible**: Implements the standard MCP server interface

## Available Tools

### `gemini_chat`
Performs text-based chat using Google Gemini API.

- **Model**: `gemini-2.0-flash-exp` (configurable)
- **Parameters**:
  - `messages` (array of objects, required): Each item has `role` and `content`
  - `model` (string, optional): Gemini model to use
- **Returns**: Text response from Gemini
- **Best for**: General conversation, Q&A, text generation

### `gemini_multimodal`
Performs multimodal chat with support for text and images.

- **Model**: `gemini-2.0-flash-exp` (configurable)
- **Parameters**:
  - `messages` (array of objects, required): Each item has `role`, `content`, and optional `images`
  - `model` (string, optional): Gemini model to use
- **Returns**: Text response from Gemini analyzing both text and images
- **Best for**: Image analysis, visual Q&A, multimodal tasks

## Prerequisites

- Python 3.11+
- Google AI API key ([Get one here](https://aistudio.google.com/app/apikey))
- Docker (optional)

## Configuration

Create a `.env` file in `mcp_servers/google_gemini/` for server config:

```bash
GEMINI_MCP_SERVER_PORT=5000
```

API keys are provided via request header (see Authentication). The server does not read the API key from `.env`.

## Authentication

Provide your Google AI API key in the request header:

```
x-api-key: YOUR_GOOGLE_AI_API_KEY
```

## Running the Server

### Direct Python

```bash
cd mcp_servers/google_gemini
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
python server.py --port 5000 --log-level INFO
```

### Docker (from repo root)

```bash
docker build -t google-gemini-mcp-server -f mcp_servers/google_gemini/Dockerfile .
docker run -p 5000:5000 google-gemini-mcp-server
```

### Command line options

- `--port`: Port to listen on (default: 5000)
- `--log-level`: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`
- `--json-response`: Return JSON for StreamableHTTP instead of SSE streams

## API Endpoints

- `/sse` — Server-Sent Events endpoint
- `/messages/` — SSE message handling endpoint
- `/mcp` — StreamableHTTP endpoint (JSON-RPC over HTTP)

## Usage

### Call via HTTP

```bash
curl -X POST \\
  -H "Content-Type: application/json" \\
  -H "Accept: application/json, text/event-stream" \\
  -H "x-api-key: YOUR_GOOGLE_AI_API_KEY" \\
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"gemini_chat","arguments":{"messages":[{"role":"user","content":"What is quantum computing?"}]}}}' \\
  http://localhost:5000/mcp
```

### Example (client-side tool call)

```python
# Text chat
response = await client.call_tool(
    "gemini_chat",
    {
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Explain quantum computing in simple terms"}
        ]
    }
)

# Multimodal with image
response = await client.call_tool(
    "gemini_multimodal",
    {
        "messages": [
            {
                "role": "user", 
                "content": "What's in this image?",
                "images": ["https://example.com/image.jpg"]
            }
        ]
    }
)
```

### Using with Claude Desktop

Add to your Claude Desktop configuration:

```json
{
  "mcpServers": {
    "google-gemini": {
      "url": "http://localhost:5000/mcp/"
    }
  }
}
```

## Response Format

The tool returns text content directly from Gemini's response.

## Error Handling

Common errors include:

- Invalid or missing `messages`
- Missing/invalid API key
- Upstream API rate limits or network failures
- Unsupported image formats (for multimodal)

All responses follow standard MCP error formatting.

Note: For the StreamableHTTP endpoint, clients must set the `Accept` header to include both `application/json` and `text/event-stream`.

## Available Gemini Models

You can specify different models in the `model` parameter:

- `gemini-2.0-flash-exp` (default) - Fast, efficient model
- `gemini-1.5-pro` - More capable model for complex tasks
- `gemini-1.5-flash` - Balanced performance and speed

## Dependencies

- mcp>=1.12.0
- google-generativeai>=0.8.0
- fastapi
- starlette
- uvicorn[standard]
- httpx
- click
- python-dotenv

## License

This project follows the same license as the parent Klavis repository.
