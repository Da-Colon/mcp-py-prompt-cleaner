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


@pytest.fixture
def sample_prompts():
    """Sample prompts for testing"""
    return {
        "simple": "help me write code",
        "complex": "I need to create a REST API with authentication, rate limiting, and database integration for a e-commerce platform",
        "vague": "fix this",
        "code_specific": "write a function that sorts an array",
    }


@pytest.fixture
def expected_outputs():
    """Expected outputs for testing"""
    return {
        "simple": {
            "cleaned": "Help me write code for [specific task] using [programming language]. The code should [specific requirements] and handle [error cases].",
            "notes": [
                "Added placeholders for specific task and language",
                "Specified requirements and error handling",
            ],
            "open_questions": [
                "What programming language?",
                "What specific task?",
                "What are the requirements?",
            ],
            "risks": ["Without specific details, the code may not meet requirements"],
            "unchanged": False,
            "quality": {
                "score": 4,
                "reasons": ["Clear structure", "Identifies missing information"],
            },
        }
    }


@pytest.fixture
def mock_json_responses():
    """Mock JSON responses from LLM"""
    return {
        "valid": '{"cleaned": "Enhanced prompt", "notes": ["Note 1"], "open_questions": [], "risks": [], "unchanged": false, "quality": {"score": 4, "reasons": ["Clear"]}}',
        "with_code_fence": '```json\n{"cleaned": "Enhanced prompt", "notes": ["Note 1"], "open_questions": [], "risks": [], "unchanged": false, "quality": {"score": 4, "reasons": ["Clear"]}}\n```',
        "embedded": 'Here is the response: {"cleaned": "Enhanced prompt", "notes": ["Note 1"], "open_questions": [], "risks": [], "unchanged": false, "quality": {"score": 4, "reasons": ["Clear"]}} and some additional text.',
        "invalid": "This is not valid JSON",
        "malformed": '{"cleaned": "Enhanced prompt", "notes": ["Note 1", "open_questions": [], "risks": [], "unchanged": false}',
    }
