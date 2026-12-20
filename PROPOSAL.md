

# Research Paper Discovery & Recommendation Agent

## Team
| Name | Roll Number | GitHub |
|---|---|---|
| Haram Abeera | 24014119-023 | https://github.com/haramabeera |
| Talha Masood | 24014119-071 | https://github.com/talhamasoood |
| Fazeel | 24014119-145 | https://github.com/Fazeel-145 |
| Usman Mahmood | 24014119-239 | https://github.com/usmanmahmood0520 |
| Nida Yousaff | 24014119-279 | https://github.com/nidayousaff |

## Idea

**One sentence:** A Research Paper Discovery & Recommendation Agent that searches the free arXiv API for academic research papers based on user-provided topics and keywords, then ranks the most relevant results.

**Who uses it and why:** Students, researchers, and university teachers can use this agent to discover relevant academic papers without manually searching through hundreds of research publications. It saves time by collecting papers and recommending those that best match the user's research interests.

## Agent Design

**What it perceives (input):**

The agent interactively receives a research topic, a list of keywords, and the maximum number of papers requested by the user through the command line. It connects to the arXiv API to retrieve research papers and collects information such as paper titles, abstracts, authors, publication dates, and unique arXiv IDs.

**How it decides:**

The agent processes the retrieved papers by examining their titles and abstracts and removing duplicate entries using their unique arXiv IDs. It calculates a keyword-based relevance score for each paper by checking for matches between the user's keywords and the paper information. The papers are then ranked according to their relevance scores, with higher-scoring papers appearing first.

**What it does (output / action):**

The agent displays ranked research paper recommendations in the terminal and generates a structured Markdown report containing paper titles, authors, publication dates, abstracts, arXiv links, relevance scores, and matched keywords. It saves the report locally in the `reports/` directory so users can review the results later.


### Diagram

```mermaid
flowchart TD
    A["User enters research topic, keywords, and result limit"] --> B["Perceive: Fetch papers using arXiv API"]
    B --> C["Extract titles, abstracts, authors, dates, and IDs"]
    C --> D["Decide: Process paper information"]
    D --> E["Remove duplicate papers"]
    E --> F["Calculate keyword-based relevance scores"]
    F --> G["Rank papers by relevance"]
    G --> H["Act: Display ranked recommendations"]
    H --> I["Generate Markdown research report"]
    I --> J["Save report locally"]
```


## Tools and Libraries

| Tool / Library | Purpose |
|---|---|
| Python 3 | Main programming language |
| arxiv Python library | Communicating with the arXiv API and retrieving research papers |
| arXiv API | Providing academic research paper information |
| Regular Expressions (re) | Supporting text processing and keyword matching |
| Logging | Recording application information and errors |
| unittest | Testing the paper-processing component |
| Markdown | Generating structured research reports |

The project uses the `arxiv` Python package, with its dependencies managed through `requirements.txt`.


## How to Run

### 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Run the Application

From the project root directory, execute:

```bash
python -m src.main
```

### 3. Enter Research Requirements

The application interactively asks the user to enter:

- Research topic
- Comma-separated keywords
- Maximum number of papers to retrieve

For example:

```text
Research Topic: Machine Learning
Keywords (comma-separated): networks, deep learning, classification
Maximum papers to retrieve (default 20): 10
```

The agent retrieves papers from arXiv, processes and ranks them, displays recommendations, and saves a Markdown report in the `reports/` directory.

### 4. Run Automated Tests

```bash
python -m unittest test_processor -v
```

## Constraints Check

- [x] The project is a real agent with Perceive, Decide, and Act stages.
- [x] The agent has at least three working parts.
- [x] The project uses local Python.
- [x] The project does not depend on n8n, Zapier, Make, or GitHub Actions.
- [x] No paid API key is required because arXiv provides a free API.
- [x] Project dependencies are listed in requirements.txt.
- [x] A README will explain installation and execution.
- [x] The project can be demonstrated within five minutes.

## Implementation Plan and Progress

| Milestone | Work Completed | Status |
|---|---|---|
| 1 | Project setup and arXiv API integration | Completed |
| 2 | Paper processing, text analysis, and duplicate detection | Completed |
| 3 | Keyword-based relevance scoring | Completed |
| 4 | Paper ranking and Markdown report generation | Completed |
| 5 | Unit testing, README documentation, requirements, and integration | Completed |

**Implementation and integration:** Haram Abeera.

The core project implementation, integration, testing, and documentation were completed by Haram Abeera.

## Risks

| Risk | Possible Solution |
|---|---|
| arXiv API may be unavailable | Keep a small sample dataset for testing |
| Relevant papers may be missed | Search using multiple keywords and check both titles and abstracts |
| Too many or too few results may be returned | Allow the user to set a maximum number of results and refine searches using multiple keywords |
| API responses may take time | Limit the number of requested papers and handle errors properly |
| Limited development time | Complete the core agent workflow before adding optional improvements |
