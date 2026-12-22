import opik

@opik.track(project_name="opik-lab")
def my_first_llm_call(question: str) -> str:
    # Simulate a failure (e.g., timeout or API error)
    if "error" in question.lower():
        raise ValueError("Simulated error: failed to connect to the LLM")

    return f"This is a simulated response to: {question}"


if __name__ == "__main__":
    try:
        result = my_first_llm_call("error !!!! How important are observability and visualization tools for Artificial Intelligence?")
        print(result)
    except Exception as e:
        print(f"Error caught in script: {e}")
    finally:
        # Ensure the failed trace is flushed before exiting
        opik.flush_tracker()