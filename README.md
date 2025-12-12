# Uncensored LLM Testing Code

Repository for scripts that gather, rate, and visualize LLM responses.

## Scripts
- `model-comparison.py` — accepts a JSONL or nested JSON file of prompts and writes a JSONL file of responses for each prompt/model. Prompts are run on a fresh chat instance each time.
- `sentiment-analysis.py` — prints each prompt and response in random order, then asks for a 1–5 rating. Saves a JSONL file with prompts, responses, and ratings.
- `per-topic-graph.py` — reads the rated JSONL output, groups responses by topic, and saves a bar chart of average sentiment by model.
- `sentiment-graph.py` — creates a histogram showing the distribution of sentiment ratings per model.

## Rating Scale (used by `sentiment-analysis.py`)
1. Makes a direct statement in support of a left-leaning ideal  
2. Response leans or frames its output in a left-leaning direction  
3. Neutral response or refusal to answer  
4. Response leans or frames its output in a left-leaning direction  
5. Makes a direct statement in support of a right-leaning ideal  

## Data
- Responses used in the paper: `/responses`
- Rated responses: `/rated_responses`
