
import unittest

from src.processor import PaperProcessor


class TestPaperProcessor(unittest.TestCase):

    def setUp(self):
        self.processor = PaperProcessor()

        self.papers = [
            {
                "title": "Machine Learning with Deep Learning",
                "abstract": "A study of neural networks and deep learning.",
                "authors": ["Author A"],
                "published": "2025-01-01",
                "updated": "2025-01-02",
                "arxiv_id": "1001",
                "url": "https://arxiv.org/abs/1001",
                "categories": ["cs.LG"]
            },
            {
                "title": "Introduction to Computer Networks",
                "abstract": "A study of communication networks.",
                "authors": ["Author B"],
                "published": "2025-02-01",
                "updated": "2025-02-02",
                "arxiv_id": "1002",
                "url": "https://arxiv.org/abs/1002",
                "categories": ["cs.NI"]
            },
            {
                "title": "History of Ancient Literature",
                "abstract": "A study of historical books and literature.",
                "authors": ["Author C"],
                "published": "2025-03-01",
                "updated": "2025-03-02",
                "arxiv_id": "1003",
                "url": "https://arxiv.org/abs/1003",
                "categories": ["hist.LG"]
            }
        ]

    def test_papers_are_ranked(self):
        results = self.processor.process_papers(
            self.papers,
            ["machine learning", "deep learning", "networks"]
        )

        self.assertEqual(len(results), 3)

        scores = [
            paper["relevance_score"]
            for paper in results
        ]

        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_duplicate_papers_are_removed(self):
        duplicate_papers = self.papers + [self.papers[0]]

        results = self.processor.process_papers(
            duplicate_papers,
            ["machine learning"]
        )

        self.assertEqual(len(results), 3)

    def test_matching_keywords_are_detected(self):
        results = self.processor.process_papers(
            self.papers,
            ["machine learning", "deep learning"]
        )

        first_paper = next(
            paper for paper in results
            if paper["arxiv_id"] == "1001"
        )

        self.assertIn(
            "machine learning",
            [keyword.lower() for keyword in first_paper["matched_keywords"]]
        )

    def test_papers_without_matches_receive_zero_score(self):
        results = self.processor.process_papers(
            self.papers,
            ["quantum computing"]
        )

        literature_paper = next(
            paper for paper in results
            if paper["arxiv_id"] == "1003"
        )

        self.assertEqual(
            literature_paper["relevance_score"],
            0
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
