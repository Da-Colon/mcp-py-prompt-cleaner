# MCP Prompt Cleaner

![Prompt Cleaner Banner](prompt-cleaner-banner-1280x640.png)

A Model Context Protocol (MCP) server that uses AI to enhance and clean raw prompts, making them more clear, actionable, and effective.

## Features

- **AI-Powered Enhancement**: Uses large language models to improve prompt clarity and specificity
- **Concise System Prompt**: Uses a structured, efficient prompt format for consistent results
- **Context-Aware Processing**: Accepts additional context to guide the enhancement process
- **Mode-Specific Optimization**: Supports both "general" and "code" modes for different use cases
- **Quality Assessment**: Provides quality scores and detailed feedback on enhanced prompts
- **Retry Logic**: Robust error handling with exponential backoff for reliability
- **MCP Integration**: Full MCP protocol compliance with stdio transport

## Installation

### Using uv (recommended)

```bash
uv sync
```

### Using pip

```bash
pip install -e .
```

## Configuration

Create a `.env` file in the project root:

```bash
# LLM API Configuration
LLM_API_ENDPOINT=https://api.openai.com/v1/chat/completions
LLM_API_KEY=your-api-key-here
LLM_MODEL=gpt-4
LLM_TIMEOUT=60
LLM_MAX_TOKENS=600

# Retry Configuration
CONTENT_MAX_RETRIES=2
```

## Running the Server

To run the MCP server:

```bash
python main.py
```

## Tool Usage

The server provides a `clean_prompt` tool that accepts:

- `raw_prompt` (required): The user's raw, unpolished prompt
- `context` (optional): Additional context about the task
- `mode` (optional): Processing mode - "general" or "code" (default: "general")
- `temperature` (optional): AI sampling temperature 0.0-1.0 (default: 0.2)

### Example Tool Call

```json
{
  "name": "clean_prompt",
  "arguments": {
    "raw_prompt": "help me write code",
    "context": "web development with Python",
    "mode": "code",
    "temperature": 0.1
  }
}
```

### Example Response

```json
{
  "cleaned": "Help me write Python code for web development. I need assistance with [specific task] using [framework/library]. The code should [requirements] and handle [error cases].",
  "notes": [
    "Added placeholders for specific task and framework",
    "Specified requirements and error handling"
  ],
  "open_questions": [
    "What specific web development task?",
    "Which Python framework?",
    "What are the exact requirements?"
  ],
  "risks": ["Without specific details, the code may not meet requirements"],
  "unchanged": false,
  "quality": {
    "score": 4,
    "reasons": ["Clear structure", "Identifies missing information", "Actionable guidance"]
  }
}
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
      "env": {
        "LLM_API_KEY": "your-api-key-here"
      }
    }
  }
}
```

### Other MCP Clients

The server uses stdio transport and can be configured with any MCP-compatible client by pointing to the `main.py` file.

## Development

### Running Tests

```bash
pytest
```

### Test Coverage

The project includes comprehensive tests for:

- JSON extraction from mixed content
- LLM client with retry logic
- Prompt cleaning functionality
- MCP protocol integration

### Project Structure

```
├── main.py                 # MCP server with tool registration
├── config.py              # Configuration management
├── schemas.py             # Pydantic models for validation
├── tools/
│   └── cleaner.py         # Main clean_prompt implementation
├── llm/
│   └── client.py          # AI API client with retry logic
├── utils/
│   └── json_extractor.py  # JSON extraction utilities
├── prompts/
│   └── cleaner.md         # AI system prompt
└── tests/                 # Comprehensive test suite
```

## Requirements

- Python 3.11+
- MCP Python SDK
- httpx for HTTP client
- pydantic for data validation
- pytest for testing

## License

[Add your license information here]
