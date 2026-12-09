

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

**What it perceives (input):** [To be completed by the assigned member]

**How it decides:** [To be completed by the assigned member]

**What it does (output / action):** [To be completed by the assigned member]

### Diagram

[To be completed by the assigned member]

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
=======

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

**What it perceives (input):** [To be completed by the assigned member]

**How it decides:** [To be completed by the assigned member]

**What it does (output / action):** [To be completed by the assigned member]

### Diagram

[To be completed by the assigned member]

## Tools and Libraries

[To be completed by the assigned member]

**How to run it:** [To be completed by the assigned member]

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
