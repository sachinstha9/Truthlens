from tavily import TavilyClient
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

client = TavilyClient(api_key=st.secrets["TAVILY_API_KEY"])

def get_relevant_articles(claim):
    evaluation = client.search(
        query=claim,
        search_depth="advanced",
        max_results=5
    )
    return evaluation
