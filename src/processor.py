
import re
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class PaperProcessor:
    """Cleans, filters, scores and ranks research papers."""

    @staticmethod
    def clean_text(text: str) -> str:
        """Normalize text for consistent keyword matching."""
        text = text.lower()
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def remove_duplicates(
        self,
        papers: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Remove duplicate papers using their arXiv IDs."""

        unique_papers = []
        seen_ids = set()

        for paper in papers:
            paper_id = paper.get("arxiv_id", "").strip()

            if not paper_id or paper_id not in seen_ids:
                if paper_id:
                    seen_ids.add(paper_id)
                unique_papers.append(paper)

        logger.info(
            "Removed %d duplicate papers.",
            len(papers) - len(unique_papers)
        )

        return unique_papers

    def calculate_score(
        self,
        paper: Dict[str, Any],
        keywords: List[str]
    ) -> Dict[str, Any]:
        """Calculate relevance score based on keyword matches."""

        title = self.clean_text(paper.get("title", ""))
        abstract = self.clean_text(paper.get("abstract", ""))

        matched_keywords = []
        score = 0

        for keyword in keywords:
            keyword_clean = self.clean_text(keyword)

            if not keyword_clean:
                continue

            title_match = keyword_clean in title
            abstract_match = keyword_clean in abstract

            if title_match:
                score += 3
                matched_keywords.append(keyword)

            elif abstract_match:
                score += 1
                matched_keywords.append(keyword)

        # Normalize score to a percentage.
        maximum_score = len(
            [k for k in keywords if self.clean_text(k)]
        ) * 3

        relevance = (
            round((score / maximum_score) * 100, 2)
            if maximum_score > 0
            else 0.0
        )

        paper["relevance_score"] = relevance
        paper["matched_keywords"] = matched_keywords

        if matched_keywords:
            paper["recommendation_reason"] = (
                "Matched keywords: "
                + ", ".join(matched_keywords)
            )
        else:
            paper["recommendation_reason"] = (
                "No supplied keywords matched the title or abstract."
            )

        return paper

    def process_papers(
        self,
        papers: List[Dict[str, Any]],
        keywords: List[str]
    ) -> List[Dict[str, Any]]:
        """Run the complete paper-processing pipeline."""

        if not papers:
            return []

        unique_papers = self.remove_duplicates(papers)

        processed_papers = [
            self.calculate_score(paper, keywords)
            for paper in unique_papers
        ]

        ranked_papers = sorted(
            processed_papers,
            key=lambda paper: paper["relevance_score"],
            reverse=True
        )

        logger.info(
            "Successfully processed and ranked %d papers.",
            len(ranked_papers)
        )

        return ranked_papers
