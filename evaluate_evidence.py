import json
import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

def evaluate_evidence(claim, evidence):

    prompt = f"""
You are an evidence evaluation system for a professional
news fact-checking application.

Evaluate the factual claim using ONLY the supplied evidence.

CLAIM:
{claim}

EVIDENCE:
{json.dumps(evidence, indent=2)}

INSTRUCTIONS:

1. Evaluate each source separately.
2. Determine whether it supports, contradicts, or is
   neutral toward the claim.
3. Evaluate relevance and source credibility.
4. Identify whether sources appear to rely on the same
   original report or evidence.
5. Pay attention to publication dates and context.
6. Identify contradictions between sources.
7. Do not treat search-result snippets as definitive proof.
8. Do not invent sources, facts, or citations.
9. If evidence is insufficient, say so.
10. Do not use your own background knowledge to fill
    gaps in the supplied evidence.

Choose exactly one overall verdict:

- SUPPORTED
- CONTRADICTED
- PARTIALLY_SUPPORTED
- MIXED
- INSUFFICIENT_EVIDENCE

Return JSON with this structure:

{{
  "verdict": "",
  "confidence": "high | medium | low",
  "explanation": "",
  "supporting_evidence": [],
  "contradicting_evidence": [],
  "limitations": [],
  "source_assessments": [
    {{
      "url": "",
      "position": "supports | contradicts | neutral",
      "relevance": "high | medium | low",
      "credibility": "high | medium | low",
      "reason": ""
    }}
  ]
}}
"""
    client = genai.Client(
      api_key=st.secrets["GEMINI_API_KEY"]
    )


    response = client.models.generate_content(
        model="models/gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)