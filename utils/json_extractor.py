import json
import re
from typing import Dict, Any


def extract_first_json_object(text: str) -> Dict[str, Any]:
    """
    Extract the first valid JSON object from text that may contain mixed content.

    Handles:
    - Clean JSON strings
    - JSON wrapped in markdown code fences (```json...```)
    - JSON embedded in prose
    - Malformed JSON with proper error handling

    Args:
        text: Input text that may contain JSON

    Returns:
        Parsed JSON object

    Raises:
        ValueError: If no valid JSON object is found
    """
    if not text or not isinstance(text, str):
        raise ValueError("Input text must be a non-empty string")

    # Remove markdown code fences
    text = re.sub(r"```json\s*\n?", "", text)
    text = re.sub(r"```\s*$", "", text)
    text = text.strip()

    # Fast path: try parsing the entire string as JSON
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Slow path: find the first complete JSON object
    return _extract_json_with_parsing(text)


def _extract_json_with_parsing(text: str) -> Dict[str, Any]:
    """
    Extract JSON by parsing character by character to find balanced braces.
    """
    start_idx = -1
    brace_depth = 0
    in_string = False
    escape_next = False

    for i, char in enumerate(text):
        if escape_next:
            escape_next = False
            continue

        if char == "\\" and in_string:
            escape_next = True
            continue

        if char == '"' and not escape_next:
            in_string = not in_string
            continue

        if not in_string:
            if char == "{":
                if start_idx == -1:
                    start_idx = i
                brace_depth += 1
            elif char == "}":
                brace_depth -= 1
                if brace_depth == 0 and start_idx != -1:
                    # Found complete JSON object
                    json_str = text[start_idx : i + 1]
                    try:
                        return json.loads(json_str)
                    except json.JSONDecodeError:
                        # Continue searching for another JSON object
                        start_idx = -1
                        continue

    raise ValueError("No valid JSON object found in text")
