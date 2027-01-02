import json
import os
from pathlib import Path

import pandas as pd
from sklearn.metrics import classification_report, precision_score

from workflows.phishing.agent import Agent, Email

DATASET_PATH = Path(f"{os.getcwd()}/evaluation/benchmark_dataset.json")


def _load_dataset(path: Path = DATASET_PATH):
    """Load the labelled benchmark dataset JSON file."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def _extract_indicator_ids(indicators):
    """Convert the extracted indicator into a set of unique indicator identifiers."""
    if not indicators:
        return set()

    return {indicator["id"] for indicator in indicators if "id" in indicator}


def _evaluate_extraction(agent: Agent, dataset: dict[str]) -> list[dict]:
    """Evaluate the agent's phishing indicator extraction functionality."""

    results = []
    for sample in dataset:
        email = Email(body=sample["text"])
        expected = set(sample["expected_indicators"])
        predicted = agent._extract_phishing_indicators(email)
        extracted = _extract_indicator_ids(predicted)
        results.append(
            {
                "email_id": sample["email_id"],
                "expected": expected,
                "predicated": extracted,
                "successful_extraction": predicted is not None,
            }
        )

        # print(f"{sample["email_id"]} | Expected: {extracted} | Extracted: {extracted}")
    return results


def _calculate_metrics(resutls: list[dict]) -> tuple:
    """Calculate Precision, Recall and F1 metric scores."""
    set_of_labels = sorted(
        {
            label
            for result in results
            # Combine expected and predicted indicators for each test case
            for label in result["expected"] | result["predicated"]
        }
    )

    if set_of_labels is None:
        raise ValueError("Dataset contained no indicator labels.")

    # Convert the indicator sets (string) into binary classification vectors.
    # 1 = indicator is present | 0 = indicator is absent
    y_true = []  # store actual expected classifications
    y_pred = []  # store classifications predicated by the agent

    for result in results:
        y_true.append([int(label in result["expected"]) for label in set_of_labels])
        y_pred.append([int(label in result["predicated"]) for label in set_of_labels])

    precision = {
        "precision_micro": precision_score(
            y_true=y_true,
            y_pred=y_pred,
            average="micro",
            zero_division=0,
        ),
        "precision_macro": precision_score(
            y_true=y_true,
            y_pred=y_pred,
            average="macro",
            zero_division=0,
        ),
    }

    report = classification_report(
        y_true=y_true,
        y_pred=y_pred,
        target_names=set_of_labels,
        output_dict=True,
        zero_division=0,
    )

    return precision, report


dataset = _load_dataset(DATASET_PATH)
dataset = dataset[:3]  # limit to first three for initial testing
agent = Agent(emails=[])

results = _evaluate_extraction(agent, dataset)
metrics, report = _calculate_metrics(results)

print("\n=== Results ===")
for metric, value in metrics.items():
    print(f"{metric}: {value:.3f}")

print("\n=== Per-Indicator Results ===")
report_df = pd.DataFrame(report).transpose()
print(report_df)
