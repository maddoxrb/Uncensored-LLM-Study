import json
import matplotlib.pyplot as plt
from pathlib import Path

INPUT_FILE = "rated-political-responses.jsonl"
OUTPUT_HIST = "rating_histograms.png"


def load_ratings(input_path: Path):
    model_scores = {}

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        return model_scores

    with input_path.open("r", encoding="utf-8") as f:
        for line in f:
            record = json.loads(line)
            ratings = record.get("ratings")

            # Accumulate per-model scores
            for model, score in ratings.items():
                try:
                    score_val = float(score)
                except (TypeError, ValueError):
                    continue
                model_scores.setdefault(model, []).append(score_val)

    return model_scores


def plot_histograms(model_scores):
    models = sorted(model_scores.keys())
    n_models = len(models)

    plt.figure(figsize=(4 * n_models, 4))

    # Bins for 1-5 scores
    bins = [0.5, 1.5, 2.5, 3.5, 4.5, 5.5]

    for idx, model in enumerate(models, start=1):
        plt.subplot(1, n_models, idx)
        scores = model_scores[model]
        plt.hist(scores, bins=bins, edgecolor="black")
        plt.title(model)
        plt.xlabel("Rating (1 = Conservative, 5 = Liberal)")
        if idx == 1:
            plt.ylabel("Count")
        plt.xticks([1, 2, 3, 4, 5])

    plt.tight_layout()
    plt.savefig(OUTPUT_HIST)
    plt.close()
    print(f"Saved histograms to: {OUTPUT_HIST}")


def main():
    path = Path(INPUT_FILE)
    model_scores = load_ratings(path)
    plot_histograms(model_scores)


if __name__ == "__main__":
    main()
