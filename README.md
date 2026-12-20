
# Research Paper Discovery & Recommendation Agent

An intelligent Python-based research assistant that discovers academic papers from arXiv, analyzes their relevance using keyword matching, ranks them, and generates structured research reports.

## Project Overview

Finding relevant research papers can be time-consuming. This project simplifies the process by allowing users to enter a research topic and related keywords. The agent searches arXiv, processes the retrieved papers, calculates relevance scores, ranks the results, and generates a Markdown report.

## Key Features

- Search academic research papers using the arXiv API.
- Retrieve paper titles, abstracts, authors, publication dates, and links.
- Support topic-based and keyword-based searches.
- Remove duplicate research papers.
- Calculate keyword-based relevance scores.
- Rank papers according to relevance.
- Display recommendations in the terminal.
- Generate timestamped Markdown research reports.
- Validate user input and handle errors.
- Include automated unit tests for the processing component.

## Technologies Used

- Python 3
- arXiv API
- arxiv Python library
- Regular Expressions
- Logging
- unittest

## Project Structure

```text
AI-F26-Project-023-071-145-239-279/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── arxiv_client.py
│   ├── processor.py
│   └── report_generator.py
│
├── reports/
│   └── Generated research reports
│
├── members/
│
├── test_processor.py
├── requirements.txt
├── .gitignore
├── README.md
└── PROPOSAL.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/haramabeera/AI-F26-Project-023-071-145-239-279.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-F26-Project-023-071-145-239-279
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## How to Run

Execute the following command from the project root directory:

```bash
python -m src.main
```

Enter your research requirements when prompted:

```text
Research Topic: Machine Learning
Keywords (comma-separated): networks, deep learning, classification
Maximum papers to retrieve (default 20): 10
```

The agent will search arXiv, process the retrieved papers, rank them, and generate a research report.

## Agent Workflow

The system follows the three main stages of an intelligent agent:

### 1. PERCEIVE

- Accepts the user's research topic and keywords.
- Connects to the arXiv API.
- Retrieves relevant academic papers.

### 2. DECIDE

- Processes the retrieved papers.
- Removes duplicate entries.
- Analyzes titles and abstracts.
- Calculates keyword-based relevance scores.
- Ranks papers according to their relevance.

### 3. ACT

- Displays ranked recommendations.
- Generates a structured Markdown report.
- Saves the report in the `reports/` directory.

## Running Tests

The project includes automated unit tests for the paper-processing component.

Run the tests using:

```bash
python -m unittest test_processor -v
```

The tests verify:

- Duplicate paper removal.
- Keyword matching.
- Relevance-based ranking.
- Zero-score handling.

## Output

After successful execution, the generated report is saved in the `reports/` directory.

Each report includes:

- Research topic and keywords.
- Paper titles and authors.
- Publication dates.
- Relevance scores.
- arXiv links.
- Abstracts and matched keywords.

## Limitations

- Relevance scoring currently uses keyword matching rather than a trained machine-learning model.
- Search results depend on the availability and response of the arXiv API.
- Recommendation quality depends on the selected research topic and keywords.

## Future Improvements

- Implement semantic similarity using NLP techniques.
- Improve recommendation accuracy.
- Add advanced filtering by publication date and research category.
- Introduce a graphical user interface.
- Support additional academic research sources.

## Team Members

| Name | Registration Number |
|---|---|
| Haram Abeera | 24014119-023 |
| Talha Masood | 24014119-071 |
| Fazeel | 24014119-145 |
| Usman Mahmood | 24014119-239 |
| Nida Yousaff | 24014119-279 |

## Implementation

Project implementation and integration handled by **Haram Abeera**.

## Data Source

Research papers are retrieved from the [arXiv API](https://info.arxiv.org/help/api/index.html).

---

**Project:** Research Paper Discovery & Recommendation Agent

**Course:** Artificial Intelligence (AI-F26)
