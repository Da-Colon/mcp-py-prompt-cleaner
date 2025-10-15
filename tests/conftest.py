import pytest
import asyncio
from unittest.mock import AsyncMock
from llm.client import LLMClient


@pytest.fixture
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def mock_llm_client():
    """Mock LLM client for testing"""
    client = AsyncMock(spec=LLMClient)
    return client
