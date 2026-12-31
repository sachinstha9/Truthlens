
import streamlit as st
import json

from scrape_news_article import scrape_news_article
from extract_claims import extract_claims
from get_relevant_articles import get_relevant_articles
from evaluate_evidence import evaluate_evidence


st.set_page_config(
    page_title="TruthLens - AI Fact Checker",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 TruthLens")
st.caption("AI-powered news article fact checker")

st.divider()

# URL input
url = st.text_input(
    "Enter news article URL",
    placeholder="https://example.com/news/article"
)

analyse = st.button("Analyse Article", type="primary")

if analyse:

    if not url.strip():
        st.warning("Please enter an article URL.")

    else:
        try:
            # Scrape article
            with st.spinner("Scraping article..."):
                article = scrape_news_article(url)

            if not article:
                st.error("Unable to scrape the article.")
                st.stop()

            article_data = json.loads(article)
            article_text = article_data["text"]

            # Display article
            st.subheader("Article Content")

            with st.expander("View scraped article", expanded=False):
                st.write(article_text)

            # Extract claims
            with st.spinner("Extracting claims..."):
                claims = extract_claims(article_text)

            if not claims or not claims.get("claims"):
                st.warning("No claims found in this article.")
                st.stop()

            st.divider()
            st.header("Fact-check Results")

            # Process each claim
            for i, claim in enumerate(claims["claims"], start=1):

                st.subheader(f"Claim {i}")
                st.info(claim["claim"])

                with st.spinner("Finding relevant evidence..."):
                    relevant_articles = get_relevant_articles(
                        claim["claim"]
                    )

                evidence = (
                    relevant_articles.get("results", [])
                    if relevant_articles else []
                )

                if evidence:
                    with st.spinner("Evaluating evidence..."):
                        evaluation = evaluate_evidence(
                            claim["claim"],
                            evidence
                        )

                else:
                    evaluation = {
                        "verdict": "INSUFFICIENT EVIDENCE",
                        "confidence": "Low",
                        "explanation": "No relevant evidence was found."
                    }

                # Verdict
                verdict = evaluation.get(
                    "verdict", "UNKNOWN"
                ).upper()

                st.markdown("**Verdict**")

                if verdict == "SUPPORTED":
                    st.success("✓ SUPPORTED")

                elif verdict == "PARTIALLY_SUPPORTED":
                    st.warning("⚠ PARTIALLY SUPPORTED")

                elif verdict == "CONTRADICTED":
                    st.error("✗ CONTRADICTED")

                else:
                    st.info(f"ℹ {verdict.replace('_', ' ')}")

                # Confidence
                confidence = evaluation.get("confidence", "Unknown")
                st.write(f"**Confidence:** {confidence}")

                # Explanation
                st.markdown("**Explanation**")
                st.write(
                    evaluation.get(
                        "explanation",
                        "No explanation provided."
                    )
                )

                # Evidence sources
                st.markdown("**Evidence Sources**")

                if evidence:
                    for j, source in enumerate(evidence, start=1):

                        title = source.get(
                            "title", f"Source {j}"
                        )

                        source_url = source.get("url", "")

                        with st.expander(title):

                            if source_url:
                                st.markdown(
                                    f"[Read original article]({source_url})"
                                )

                            st.write(
                                source.get(
                                    "content",
                                    source.get("snippet", "No content available.")
                                )
                            )

                else:
                    st.warning("No evidence sources found.")

                # Optional raw JSON
                with st.expander("View raw evaluation JSON"):
                    st.json(evaluation)

                st.divider()

            st.success("Article analysis completed!")

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
