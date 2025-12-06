import os
import json
import logging
import functools
from typing import Dict, Any
from dotenv import load_dotenv
import google.generativeai as genai

from.custom_exceptions import LLMAPIError



class LLMCliennt:
    def __init__(self,) -> None:

        self._cache = {}


        load_dotenv() # Just loaded my API key from .env file
        api_key = os.getenv("GOOGLE_API_KEY")
    
        if not api_key:
          raise LLMAPIError("API key not found. Please set GOOGLE_API_KEY in your environment variables.")
              # Returns an error if API key is missing


        genai.configure(api_key = api_key)

        self.model = genai.Model.get("gemini-pro")



    def _get_cache(self, key: str):
      return self._cache.get(key)
    
    def _save_cache(self, key: str, value: Any):
      self._cache[key] = value

    # TODO: Add caching decorator here?
    def summarize(self, tacext: str) -> str:
      return ''

    def extract_entities(self, text: str) -> Dict [str, Any]:
        """Extracts entities and returns a dictionary."""
        return {}
  