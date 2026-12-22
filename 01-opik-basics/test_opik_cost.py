import opik
from opik import opik_context

@opik.track(project_name="opik-lab", type="llm")
def my_first_llm_call(question: str) -> str:
    response = f"This is a simulated response to: {question}"

    # Register model and token usage so Opik calculates the cost automatically
    opik_context.update_current_span(
        model="gpt-4o-mini",
        provider="openai",
        usage={
            "prompt_tokens": 120,
            "completion_tokens": 350,
            "total_tokens": 470,
        },
    )

    return response


if __name__ == "__main__":
    question = "How important are observability and visualization tools for Artificial Intelligence?"
    print(my_first_llm_call(question))
    opik.flush_tracker()