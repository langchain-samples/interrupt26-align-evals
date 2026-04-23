import json
import os
import requests
from datetime import datetime, timedelta, timezone

from dotenv import load_dotenv

load_dotenv()

LANGSMITH_API_KEY = os.environ["LANGSMITH_API_KEY"]
LANGSMITH_ENDPOINT = os.environ.get("LANGSMITH_ENDPOINT", "https://api.smith.langchain.com")

DATASET_DIR = os.path.join(os.path.dirname(__file__), "dataset")
EXERCISES = [
    {
        "dataset_name": "interrupt-pii-detection",
        "jsonl_file": os.path.join(DATASET_DIR, "pii_detection.jsonl"),
        "experiment_prefix": "pii-detection",
    },
    {
        "dataset_name": "interrupt-handoff-accuracy",
        "jsonl_file": os.path.join(DATASET_DIR, "handoff_accuracy.jsonl"),
        "experiment_prefix": "handoff-accuracy",
    },
]


def load_rows(path: str) -> list[dict]:
    rows = []
    with open(path) as f:
        for line in f:
            rows.append(json.loads(line))
    return rows


def make_results(rows: list[dict], base_time: datetime) -> list[dict]:
    results = []
    offset = 0.0
    for i, row in enumerate(rows):
        row_start = base_time + timedelta(seconds=offset)
        latency = row.get("metadata", {}).get("latency_seconds", 7.0)
        row_end = row_start + timedelta(seconds=latency)
        offset += latency + 1

        results.append({
            "inputs": row["inputs"],
            "actual_outputs": row["actual_outputs"],
            "start_time": row_start.isoformat(),
            "end_time": row_end.isoformat(),
            "run_metadata": {
                "ls_model_name": "gpt-4o",
                "ls_provider": "openai",
            },
        })
    return results


def upload_experiment(results: list[dict], experiment_name: str, dataset_name: str, base_time: datetime):
    last_end = max(r["end_time"] for r in results)
    end = datetime.fromisoformat(last_end) + timedelta(seconds=1)
    body = {
        "experiment_name": experiment_name,
        "dataset_name": dataset_name,
        "experiment_start_time": base_time.isoformat(),
        "experiment_end_time": end.isoformat(),
        "results": results,
    }
    resp = requests.post(
        f"{LANGSMITH_ENDPOINT}/api/v1/datasets/upload-experiment",
        json=body,
        headers={"x-api-key": LANGSMITH_API_KEY},
    )
    if not resp.ok:
        print(f"Error {resp.status_code}: {resp.text}")
        resp.raise_for_status()
    data = resp.json()
    print(f"  Dataset: {data['dataset']['name']} ({data['dataset']['id']})")
    print(f"  Experiment: {data['experiment']['name']} ({data['experiment']['id']})")
    return data


if __name__ == "__main__":
    base_time = datetime.now(timezone.utc)
    ts = base_time.strftime('%Y%m%d-%H%M%S')

    for exercise in EXERCISES:
        rows = load_rows(exercise["jsonl_file"])
        print(f"Loaded {len(rows)} examples from {exercise['jsonl_file']}")

        print(f"\nUploading {len(rows)} examples to {exercise['dataset_name']}...")
        results = make_results(rows, base_time)
        experiment_name = f"{exercise['experiment_prefix']}-{ts}"
        upload_experiment(results, experiment_name, exercise["dataset_name"], base_time)
