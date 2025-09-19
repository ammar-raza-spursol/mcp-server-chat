# MCP Server Chat API

A FastAPI-based chat API that connects to MCP (Model Context Protocol) servers for Atlassian (Confluence/JIRA) and Notion integration.

## Overview

This API provides a chat endpoint that leverages MCP servers to interact with various services like Confluence, JIRA, and Notion through natural language queries.

## Prerequisites

- Docker and Docker Compose installed
- API tokens for the services you want to integrate:
  - Atlassian API tokens for Confluence and JIRA
  - Notion API token (optional)
  - OpenAI API key

## Quick Start

1. **Set up environment variables**:
   ```bash
   cp env.example .env
   ```
   Edit `.env` with your actual API keys and URLs.

2. **Run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

3. **Access the API**:
   - API Base URL: http://localhost:8080
   - API Documentation: http://localhost:8080/docs

## Environment Variables

Copy `env.example` to `.env` and configure:

### Required
- `OPENAI_API_KEY`: Your OpenAI API key
- `CONFLUENCE_URL`: Your Atlassian Confluence URL
- `CONFLUENCE_USERNAME`: Your Confluence username/email
- `CONFLUENCE_API_TOKEN`: Your Confluence API token
- `JIRA_URL`: Your Atlassian JIRA URL  
- `JIRA_USERNAME`: Your JIRA username/email
- `JIRA_API_TOKEN`: Your JIRA API token

### Optional
- `OPENAPI_MCP_HEADERS`: Notion API headers (JSON format)

## API Endpoints

### POST /chat
Send a chat message and receive an AI response that can interact with your configured MCP servers.

**Request:**
```json
{
  "message": "What are the open tickets in the current sprint?"
}
```

**Response:**
```json
{
  "response": "Here are the open tickets in the current sprint: [ticket details]"
}
```

## Development

### Running Locally (without Docker)

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables in `.env`

3. Run the API:
   ```bash
   python main.py
   ```

### Docker Build

```bash
# Build the image
docker build -t mcp-chat-api .

# Run the container
docker run -p 8080:8080 --env-file .env -v /var/run/docker.sock:/var/run/docker.sock mcp-chat-api
```

## Testing

The `app.py` file provides a simple Streamlit interface for testing the API:

```bash
streamlit run app.py
```

The `ingest_confluence.py` file contains test code for JIRA server connectivity.

## Architecture

- **FastAPI Server**: Main API application
- **MCP Clients**: Connects to dockerized MCP servers for different services
- **LangGraph Agent**: Uses GPT-4o with MCP tools for intelligent responses

## Troubleshooting

1. **MCP servers not connecting**: Ensure Docker is running and accessible
2. **API authentication errors**: Verify your API tokens in `.env` file
3. **Port conflicts**: Make sure port 8080 is available

### View Logs
```bash
docker-compose logs
```

## License

[Add your license information here]
