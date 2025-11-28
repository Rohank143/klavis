FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY mcp_servers/google_gemini/requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the server code
COPY mcp_servers/google_gemini/ .

# Expose the default port
EXPOSE 5000

# Set environment variables
ENV GEMINI_MCP_SERVER_PORT=5000

# Run the server
CMD ["python", "server.py", "--port", "5000"]
