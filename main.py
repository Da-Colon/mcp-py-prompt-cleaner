import asyncio
import logging
from mcp.server import Server
from mcp.server.stdio import stdio_server
from tools.cleaner import clean_prompt
from schemas import CleanPromptInput, CleanPromptOutput

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Server("mcp-py-prompt-cleaner")


@app.call_tool()
async def clean_prompt_tool(
    raw_prompt: str, context: str = "", mode: str = "general", temperature: float = 0.2
) -> CleanPromptOutput:
    """
    Enhance and clean raw prompts using AI.

    Args:
        raw_prompt: The user's raw, unpolished prompt
        context: Additional context about the task
        mode: Processing mode - "general" or "code" (default: "general")
        temperature: AI sampling temperature 0.0-1.0 (default: 0.2)

    Returns:
        CleanPromptOutput with enhanced prompt and metadata
    """
    logger.info("clean_prompt tool called with mode: %s", mode)

    try:
        result = await clean_prompt(
            raw_prompt=raw_prompt,
            context=context,
            mode=mode,
            temperature=temperature,
        )
        return result
    except Exception as e:
        logger.error("Error in clean_prompt tool: %s", e)
        raise


@app.list_tools()
async def list_tools() -> list:
    """List available tools"""
    return [
        {
            "name": "clean_prompt",
            "description": "Enhance and clean raw prompts using AI. Accepts raw_prompt, context, mode (code/general), and temperature parameters.",
            "inputSchema": CleanPromptInput.model_json_schema(),
        }
    ]


async def main():
    async with stdio_server() as streams:
        await app.run(streams[0], streams[1], app.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
