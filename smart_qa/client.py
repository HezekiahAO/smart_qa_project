import os
import json
import logging
import functools
from typing import Dict, Any


class LLMClient:
    def __init__(self) -> None:
        # TODO: Load API key and configure genai
        pass

    # TODO: Add caching decorator here?
    def summarize(self, text: str) -> str:
      return ''

    def extract_entities(self, text: str) -> Dict [str, Any]:
        """Extracts entities and returns a dictionary."""
        return {}