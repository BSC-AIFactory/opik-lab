import os
import opik
from opik.evaluation import evaluate
from opik.evaluation.metrics import AnswerRelevance, Hallucination

if not os.environ.get("GEMINI_API_KEY"):
    raise ValueError(
        "GEMINI_API_KEY not found. Run in your terminal first:\n"
        'export GEMINI_API_KEY="AIza..."'
    )

opik_client = opik.Opik()
dataset = opik_client.get_dataset(name="ragas-golden-dataset_2026-12-22")  # use your exact dataset name

#judge_model = "gemini/gemini-3.8-flash"
judge_model = "gemini/gemini-3.5-flash-lite"  # or "gemini/gemini-3.8-turbo" for a faster, cheaper option

relevance_metric = AnswerRelevance(model=judge_model)
hallucination_metric = Hallucination(model=judge_model)

# Evaluation task
def evaluation_task(dataset_item: dict) -> dict:
    question = dataset_item["user_input"]
    context = dataset_item["reference_contexts"]

    simulated_output = (
        "AI observability tools are essential for tracking latency, token costs, "
        "and detecting hallucinations in production systems."
    )

    return {
        "input": question,
        "output": simulated_output,
        "context": [context] if isinstance(context, str) else context,
        "reference": dataset_item["reference"],
    }

if __name__ == "__main__":
    evaluate(
        experiment_name="exp-llm-judge-gemini",
        dataset=dataset,
        task=evaluation_task,
        scoring_metrics=[relevance_metric, hallucination_metric],
 #       scoring_metrics=[relevance_metric],
        project_name="opik-lab",
    )
    print("Done. Check the Experiments tab in Opik to see the scores and reasoning.")