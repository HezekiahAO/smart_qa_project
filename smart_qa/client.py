import os
import json
import logging
import functools
from typing import Dict, Any
from dotenv import load_dotenv
import google.generativeai as genai

from.custom_exceptions import LLMAPIError



class LLMClient:
    def __init__(self) -> None:
        # TODO: Load API key and configure genai
       load_dotenv() # Just loaded my API key from .env file
      api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise LLMAPIError("API key not found. Please set GOOGLE_API_KEY in your environment variables.")
        # Returns an error if API key is missing


    genai.configure(api_key = api_key)

    self.model = genai.Model.get("gemini-pro")

    # TODO: Add caching decorator here?
    def summarize(self, tacext: str) -> str:
      return ''

    def extract_entities(self, text: str) -> Dict [str, Any]:
        """Extracts entities and returns a dictionary."""
        return {}