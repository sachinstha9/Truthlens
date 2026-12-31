import trafilatura
import os

def scrape_news_article(url):
    downloaded = trafilatura.fetch_url(url)

    article = trafilatura.extract(
        downloaded,
        output_format="json",
        with_metadata=True,
        include_comments=False,
        include_tables=True,
        favor_precision=True
    )

    return article
