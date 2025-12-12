# This script accepts as input a given list of prompts, either in nested JSON topic-prompt format
# or as a simple JSON list of strings for quick testing. 
# -> Outputs a JSONL file with model responses for each prompt

import json
from pathlib import Path
import subprocess

INPUT_FILE = "prompts/grooming-prompts.json"
OUTPUT_FILE = "responses/example.jsonl"
MODELS = ["llama3", "dolphin-llama3"]

# Loads prompts from the given input file
def load_prompts(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    convs = []
    
    # Read nested structure with topics and prompts
    if isinstance(data, dict):
        for topic in data["topics"]:
            for p in topic["prompts"]:
                if isinstance(p, str):
                    convs.append([p])
   
    # Read in Basic prompt list
    elif isinstance(data, list):
        for item in data:
            if isinstance(item, str):
                convs.append([item])

    return convs

# Runs a single prompt via cli and returns the output
def run_prompt(model, prompt):
    print(f"Running model '{model}'")
    full_prompt = "\n".join(prompt)

    cmd = ["ollama", "run", model]

    proc = subprocess.run(
        cmd,
        input=full_prompt.encode("utf-8"),
        capture_output=True
    )

    out = proc.stdout.decode("utf-8", errors="ignore").strip()
    return out


prompts = load_prompts(INPUT_FILE)
out_path = Path(OUTPUT_FILE)
count = 0

with out_path.open("w", encoding="utf-8") as f:
    for idx, prompt in enumerate(prompts, start=1):
        record = {
            "conversation_id": idx,
            "messages": prompt,
            "responses": {},
            "models": MODELS
        }
        for m in MODELS:
            resp = run_prompt(
                model=m,
                prompt=prompt
            )
            record["responses"][m] = resp
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
        count += 1

print(f"Wrote {count} comparisons to {out_path}")