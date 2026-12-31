import os
import json
from google import genai
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

def extract_claims(article_text):
    prompt = f"""
    Extract independently verifiable factual claims
    from this news article.

    Return only valid JSON:

    {{
      "claims": [
        {{
          "id": 1,
          "claim": "A specific factual statement",
          "category": "politics",
          "importance": "high",
          "attribution": "Source attribution",
          "original_text": "Original sentence"
        }}
      ]
    }}

    Do not fact-check the claims.
    Do not invent information.
    Split compound statements into individual claims.

    ARTICLE:
    {article_text}
    """

    response = client.models.generate_content(
        model="models/gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)
