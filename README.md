# Latest News Fetcher MCP Server

A Model Context Protocol (MCP) server that provides real-time news search capabilities using the RapidAPI Real-Time News Data API.

## Features

- **Real-time News Search**: Fetch the latest news articles based on a search query.
- **Localized Content**: configured to fetch English language news from India.
- **MCP Compliance**: Fully compatible with the Model Context Protocol.

## Architecture

This sequence diagram illustrates how a user's request flows through the MCP server to the external API.

```mermaid
sequenceDiagram
    participant User
    participant MCP Client
    participant MCP Server
    participant RapidAPI

    User->>MCP Client: Request "news about [Query]"
    MCP Client->>MCP Server: Call tool fetch_news(query="[Query]")
    MCP Server->>RapidAPI: HTTPS GET /search?query=[Query]&country=IN&lang=en...
    RapidAPI-->>MCP Server: JSON Response (News Data)
    MCP Server-->>MCP Client: Tool Result (JSON string)
    MCP Client-->>User: Display News Information
```

## Tools

### `fetch_news`

Searches for news articles.

- **Arguments**:
  - `query` (string): The topic or keyword to search for (e.g., "Technology", "Cricket").
- **Returns**: A JSON string containing the search results from the API.
- **Default Behavior**:
  - `limit`: 5 results
  - `time_published`: Last 24 hours ("1d")
  - `country`: India ("IN")
  - `lang`: English ("en")

## Setup and Usage

### Prerequisites

- Python 3.12 or higher
- `uv` package manager (recommended)

### Installation

1. Clone or navigate to this directory.
2. Install dependencies:
   ```bash
   uv sync
   ```

### Running the Server

You can run the server in development mode using `mcp`:

```bash
uv run mcp dev server.py
```

This will start the MCP inspector, allowing you to test the tool directly in your browser.

### Configuration

The API key and host are currently configured directly in `server.py`. For production use, it is recommended to move these to environment variables.
