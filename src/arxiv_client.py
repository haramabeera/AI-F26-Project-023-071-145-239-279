
import arxiv
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class ArxivClient:
    """Fetches research paper metadata from the arXiv API."""

    def __init__(self):
        self.client = arxiv.Client(
            page_size=50,
            delay_seconds=3,
            num_retries=3
        )

    def search_papers(
        self,
        topic: str,
        keywords: List[str],
        max_results: int = 20
    ) -> List[Dict[str, Any]]:
        """
        Search arXiv and return structured research paper metadata.
        """

        if not topic.strip():
            raise ValueError("Research topic cannot be empty.")

        query_parts = [f'all:"{topic.strip()}"']

        for keyword in keywords:
            keyword = keyword.strip()
            if keyword:
                query_parts.append(f'all:"{keyword}"')

        query = " OR ".join(query_parts)

        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance
        )

        papers = []

        try:
            for result in self.client.results(search):
                paper = {
                    "title": result.title.strip(),
                    "abstract": result.summary.strip(),
                    "authors": [
                        author.name for author in result.authors
                    ],
                    "published": result.published.strftime("%Y-%m-%d"),
                    "updated": result.updated.strftime("%Y-%m-%d"),
                    "arxiv_id": result.get_short_id(),
                    "url": result.entry_id,
                    "categories": result.categories
                }

                papers.append(paper)

            logger.info("Fetched %d papers from arXiv.", len(papers))

        except Exception as error:
            logger.exception("Failed to retrieve papers from arXiv.")
            raise RuntimeError(
                f"Could not fetch research papers: {error}"
            ) from error

        return papers
