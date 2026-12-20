
import logging
import sys

from .arxiv_client import ArxivClient
from .processor import PaperProcessor
from .report_generator import ReportGenerator


# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def display_banner():
    print("\n" + "=" * 65)
    print("       RESEARCH PAPER DISCOVERY & RECOMMENDATION AGENT")
    print("=" * 65)
    print("       Discover | Analyze | Rank | Recommend")
    print("=" * 65)


def get_user_input():
    print("\nEnter your research requirements:\n")

    topic = input("Research Topic: ").strip()

    if not topic:
        raise ValueError("Research topic cannot be empty.")

    keyword_input = input(
        "Keywords (comma-separated): "
    ).strip()

    keywords = [
        keyword.strip()
        for keyword in keyword_input.split(",")
        if keyword.strip()
    ]

    if not keywords:
        keywords = [topic]

    max_input = input(
        "Maximum papers to retrieve (default 20): "
    ).strip()

    if max_input:
        try:
            max_results = int(max_input)

            if not 1 <= max_results <= 100:
                raise ValueError

        except ValueError:
            raise ValueError(
                "Please enter a number between 1 and 100."
            )
    else:
        max_results = 20

    return topic, keywords, max_results


def display_results(papers):
    print("\n" + "=" * 65)
    print("                 RECOMMENDATION RESULTS")
    print("=" * 65)

    if not papers:
        print("\nNo research papers were found.")
        return

    for index, paper in enumerate(papers, start=1):
        print(f"\n{index}. {paper['title']}")
        print("-" * 65)

        print(
            f"Relevance Score : {paper['relevance_score']}%"
        )
        print(
            f"Authors         : {', '.join(paper['authors'])}"
        )
        print(
            f"Published       : {paper['published']}"
        )
        print(
            f"Matched Keywords: "
            f"{', '.join(paper['matched_keywords']) or 'None'}"
        )
        print(f"Paper Link      : {paper['url']}")

    print("\n" + "=" * 65)


def main():
    display_banner()

    try:
        topic, keywords, max_results = get_user_input()

        print(
            "\n[1/3] PERCEIVE: "
            "Searching arXiv for research papers..."
        )

        arxiv_client = ArxivClient()

        papers = arxiv_client.search_papers(
            topic=topic,
            keywords=keywords,
            max_results=max_results
        )

        print(f"Successfully retrieved {len(papers)} papers.")

        print(
            "\n[2/3] DECIDE: "
            "Processing and ranking papers..."
        )

        processor = PaperProcessor()

        
        scoring_keywords = [topic] + keywords

        ranked_papers = processor.process_papers(
            papers=papers,
            keywords=scoring_keywords
        )

        display_results(ranked_papers)

        print(
            "\n[3/3] ACT: "
            "Generating research report..."
        )

        report_generator = ReportGenerator()

        report_path = report_generator.generate_report(
            topic=topic,
            keywords=keywords,
            papers=ranked_papers
        )

        print("\n" + "=" * 65)
        print("SUCCESS! YOUR RESEARCH REPORT IS READY.")
        print("=" * 65)

        print(f"\nReport saved at:\n{report_path.resolve()}")
        print("\nThank you for using our Research Agent!")

    except KeyboardInterrupt:
        print("\n\nApplication stopped by user.")
        sys.exit(0)

    except (ValueError, RuntimeError) as error:
        print(f"\nERROR: {error}")
        sys.exit(1)

    except Exception as error:
        logging.exception("Unexpected application error.")
        print(f"\nAn unexpected error occurred: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
