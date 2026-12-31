# TruthLens

TruthLens is an AI-powered news article fact-checking application built with Streamlit. It extracts verifiable factual claims from a news article URL, searches for supporting evidence, and evaluates each claim against the retrieved sources.

## Features

- Scrapes article text from a public news URL
- Extracts independently verifiable factual claims with Google Gemini
- Searches for relevant sources with Tavily
- Evaluates support, contradiction, context, and source credibility
- Displays verdicts, confidence levels, explanations, and evidence in the browser
- Shows raw evaluation JSON for further inspection

## Verdicts

| Verdict | Meaning |
|---|---|
| `SUPPORTED` | The supplied evidence supports the claim |
| `PARTIALLY_SUPPORTED` | The evidence supports part of the claim but not all of it |
| `CONTRADICTED` | The supplied evidence conflicts with the claim |
| `MIXED` | The evidence contains both supporting and contradictory information |
| `INSUFFICIENT_EVIDENCE` | The available evidence does not establish the claim |

Verdicts are based on retrieved evidence and should be reviewed as an aid, not as definitive proof or legal advice.

## Requirements

- Python 3.10 or newer
- A Google Gemini API key
- A Tavily API key

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/sachinstha9/Truthlens.git
   cd Truthlens
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, activate it with:

   ```bash
   .venv\Scripts\activate
   ```

3. Install the dependencies:

   ```bash
   pip install streamlit google-genai tavily-python trafilatura
   ```

4. Create `.streamlit/secrets.toml` in the project root:

   ```toml
   GEMINI_API_KEY = "your_gemini_api_key"
   TAVILY_API_KEY = "your_tavily_api_key"
   ```

## Running the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

Open the local URL shown by Streamlit, enter a public article URL, and select **Analyse Article**.

## How It Works

1. `scrape_news_article.py` downloads the URL and extracts the article body with Trafilatura.
2. `extract_claims.py` asks Gemini to identify individual, independently verifiable claims.
3. `get_relevant_articles.py` searches Tavily for up to five relevant sources for each claim.
4. `evaluate_evidence.py` asks Gemini to assess the claim using only the retrieved evidence.
5. `app.py` presents the verdict, confidence, explanation, source excerpts, and raw JSON in Streamlit.

## Project Structure

```text
.
├── app.py                    # Streamlit interface and analysis workflow
├── scrape_news_article.py    # Article URL scraping
├── extract_claims.py         # Claim extraction with Gemini
├── get_relevant_articles.py  # Evidence search with Tavily
├── evaluate_evidence.py      # Evidence and credibility evaluation
└── .streamlit/
    └── secrets.toml          # Local Streamlit API keys
```

## Streamlit Secrets

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | API key used for claim extraction and evidence evaluation |
| `TAVILY_API_KEY` | API key used to search for relevant evidence |

Configure these values in `.streamlit/secrets.toml` for local development. On Streamlit Community Cloud, add the same values under **App settings > Secrets**. Keep API keys out of source control; the repository `.gitignore` excludes the entire `.streamlit` directory.

## Limitations

- Some websites block scraping or require JavaScript.
- Search results may be incomplete or duplicate the same underlying report.
- AI-generated verdicts can contain errors and must not replace human fact-checking.
- Evidence availability and extraction quality may affect confidence.

## Contributing

Contributions are welcome. For focused changes, open an issue or submit a pull request with a clear description and testing details.

## License

No license has been specified for this repository. Copyright remains with the repository owner unless a license is added.
