# MCP Prompt Cleaner

A Model Context Protocol (MCP) server for prompt cleaning and text processing functionality.

## Installation

### Using uv (recommended)

```bash
uv sync
```

### Using pip

```bash
pip install -e .
```

## Running the Server

To run the MCP server:

```bash
python main.py
```

## MCP Client Configuration

### Claude Desktop

Add this to your Claude Desktop configuration file:

```json
{
  "mcpServers": {
    "mcp-py-prompt-cleaner": {
      "command": "python",
      "args": ["/path/to/your/project/main.py"],
      "env": {}
    }
  }
}
```

### Other MCP Clients

The server uses stdio transport and can be configured with any MCP-compatible client by pointing to the `main.py` file.

## Development

This project uses Python 3.11+ and the MCP Python SDK. The server is designed to be extended with specific prompt cleaning tools and resources as needed.

## License

[Add your license information here]
