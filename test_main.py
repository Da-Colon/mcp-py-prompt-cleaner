import pytest
from main import app


def test_server_instantiation():
    """Test that the MCP server can be instantiated."""
    assert app is not None
    assert app.name == "mcp-py-prompt-cleaner"


def test_imports():
    """Test that all required modules can be imported."""
    import asyncio
    from mcp.server import Server
    from mcp.server.stdio import stdio_server

    # If we get here without exceptions, imports are working
    assert True


if __name__ == "__main__":
    pytest.main([__file__])
