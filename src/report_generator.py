
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any


class ReportGenerator:
    """Generates professional Markdown research reports."""

    def __init__(self, output_directory: str = "reports"):
        self.output_directory = Path(output_directory)
        self.output_directory.mkdir(parents=True, exist_ok=True)

    def generate_report(
        self,
        topic: str,
        keywords: List[str],
        papers: List[Dict[str, Any]]
    ) -> Path:
        """Generate and save a Markdown research report."""

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"research_report_{timestamp}.md"
        report_path = self.output_directory / filename

        report = []

        report.append("# Research Paper Discovery Report\n")
        report.append("---\n")
        report.append(f"**Research Topic:** {topic}\n")
        report.append(
            f"**Keywords:** {', '.join(keywords) if keywords else 'None'}\n"
        )
        report.append(
            f"**Generated On:** {datetime.now().strftime('%d %B %Y, %I:%M %p')}\n"
        )
        report.append(f"**Total Papers Found:** {len(papers)}\n")
        report.append("\n---\n")
        report.append("## Research Paper Recommendations\n")

        if not papers:
            report.append(
                "No research papers were found for the supplied topic.\n"
            )

        for index, paper in enumerate(papers, start=1):
            report.append(f"### {index}. {paper['title']}\n")

            report.append(
                f"**Relevance Score:** "
                f"{paper.get('relevance_score', 0)}%\n"
            )

            report.append(
                f"**Authors:** {', '.join(paper.get('authors', []))}\n"
            )

            report.append(
                f"**Published:** {paper.get('published', 'N/A')}\n"
            )

            report.append(
                f"**arXiv ID:** {paper.get('arxiv_id', 'N/A')}\n"
            )

            report.append(
                f"**Paper Link:** [Read Research Paper]({paper.get('url', '')})\n"
            )

            report.append(
                f"**Matched Keywords:** "
                f"{', '.join(paper.get('matched_keywords', [])) or 'None'}\n"
            )

            report.append(
                f"**Recommendation Reason:** "
                f"{paper.get('recommendation_reason', 'N/A')}\n"
            )

            report.append("\n**Abstract:**\n\n")
            report.append(f"{paper.get('abstract', 'No abstract available.')}\n")
            report.append("\n---\n")

        report.append(
            "\n*Generated automatically by the Research Paper "
            "Discovery & Recommendation Agent.*\n"
        )

        report_path.write_text(
            "\n".join(report),
            encoding="utf-8"
        )

        return report_path
