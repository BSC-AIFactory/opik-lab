import opik
from opik.evaluation import evaluate
from opik.evaluation.metrics import LevenshteinRatio

opik_client = opik.Opik()
dataset = opik_client.get_dataset(name="ragas-golden-dataset_2026-12-22")

# Instantiate the metric (optional: case_sensitive=False to ignore uppercase/lowercase)
levenshtein_metric = LevenshteinRatio(case_sensitive=False)

def evaluation_task(dataset_item: dict) -> dict:
    question = dataset_item["user_input"]

    simulated_output = "Observability tools are critical for monitoring latency, cost, and debugging AI systems."

    return {
        "input": question,
        "output": simulated_output,
        "reference": dataset_item["reference"],
    }

if __name__ == "__main__":
    evaluate(
        experiment_name="exp-levenshtein-demo",
        dataset=dataset,
        task=evaluation_task,
        scoring_metrics=[levenshtein_metric],
        project_name="opik-lab",
    )
    print("Done. Check the Experiments tab in Opik.")