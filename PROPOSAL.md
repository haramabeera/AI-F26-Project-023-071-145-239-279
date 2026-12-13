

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

**One sentence:** A Research Paper Discovery & Recommendation Agent that searches the free arXiv API for academic research papers based on user-provided topics and keywords, then filters and ranks the most relevant results.

**Who uses it and why:** Students, researchers, and university teachers can use this agent to discover relevant academic papers without manually searching through hundreds of research publications. It saves time by collecting papers and recommending those that best match the user's research interests.


## Agent Design

**What it perceives (input):**

The agent receives a research topic, a list of keywords, and the maximum number of papers requested by the user through command-line arguments. It uses the arXiv API to retrieve research papers and collects information such as paper titles, abstracts, authors, publication dates, and unique arXiv IDs.

**How it decides:**

The agent processes the retrieved papers by cleaning the text and removing duplicate entries using their unique arXiv IDs. It then calculates a relevance score for each paper by checking how frequently the user's keywords appear in its title and abstract. Matches in the title receive a higher weight than matches in the abstract. Based on these scores, the agent filters and ranks the papers to identify the most relevant research publications.

**What it does (output / action):**

The agent generates a structured Markdown report containing the recommended papers, their titles, authors, publication dates, abstracts, arXiv links, relevance scores, and brief reasons for their recommendations. It saves the report locally so users can review the selected research papers later.

### Diagram

```mermaid
flowchart TD
    A["User enters research topic, keywords, and result limit"] --> B["Perceive: Fetch papers using arXiv API"]
    B --> C["Extract titles, abstracts, authors, dates, and IDs"]
    C --> D["Clean and process paper information"]
    D --> E["Remove duplicate papers"]
    E --> F["Decide: Calculate keyword relevance scores"]
    F --> G["Filter and rank relevant papers"]
    G --> H{"Relevant papers found?"}
    H -->|Yes| I["Act: Generate Markdown research report"]
    I --> J["Save report locally"]
    H -->|No| K["Display a no relevant papers message"]
```


## Tools and Libraries

| Tool / Library | Purpose |
|---|---|
| Python | Main programming language for developing the agent |
| Requests | Sending HTTP requests to the arXiv API |
| arXiv API | Retrieving academic research paper information |
| Pandas | Organizing and processing paper data |
| Regular Expressions (re) | Cleaning and matching text and keywords |
| argparse | Accepting user input through command-line arguments |
| Markdown | Generating a readable research paper report |


**How to run it:**
```bash
pip install -r requirements.txt
python main.py --topic "machine learning" --keywords "deep learning, neural networks" --max-results 20
```
The project will run locally using Python. Its dependencies will be listed in requirements.txt.

## Constraints Check

- [x] The project is a real agent with Perceive, Decide, and Act stages.
- [x] The agent has at least three working parts.
- [x] The project uses local Python.
- [x] The project does not depend on n8n, Zapier, Make, or GitHub Actions.
- [x] No paid API key is required because arXiv provides a free API.
- [x] Dependencies will be listed in requirements.txt.
- [x] A README will explain installation and execution.
- [x] The project can be demonstrated within five minutes.

## Plan

| Milestone | Goal | Owner |
|---|---|---|
| 1 | Project setup and arXiv API data collection | Haram |
| 2 | Data processing, cleaning, and duplicate detection | Talha |
| 3 | Keyword relevance scoring and filtering | Fazeel |
| 4 | Paper ranking and Markdown report generation | Usman |
| 5 | Testing, README, requirements, and final demonstration | Nida and all members |

## Risks

| Risk | Possible Solution |
|---|---|
| arXiv API may be unavailable | Keep a small sample dataset for testing |
| Relevant papers may be missed | Search using multiple keywords and check both titles and abstracts |
| Too many or too few results may be returned | Allow the user to set a maximum number of results and use a relevance threshold |
| API responses may take time | Limit the number of requested papers and handle errors properly |
| Limited development time | Complete the core agent workflow before adding optional improvements |
