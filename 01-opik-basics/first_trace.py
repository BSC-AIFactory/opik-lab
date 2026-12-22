import opik

@opik.track(project_name="opik-lab")
def my_first_llm_call(question: str) -> str:
    # Simulate an LLM call
    response = f"""This is a simulated response to: {question} =>

    Observability and visualization tools are essential for the successful development, deployment, and operation of AI systems. They provide visibility into how AI models behave, perform, and make decisions.

    They help organizations monitor model performance, detect anomalies, identify data drift, understand unexpected outputs, troubleshoot issues, and ensure reliability.

    As AI systems become increasingly complex, especially with Generative AI and autonomous agents, observability is no longer just an operational capability — it is a fundamental requirement for transparency, trust, governance, and continuous improvement.

    You cannot effectively manage, optimize, or trust what you cannot see or measure.
    """

    return response

if __name__ == "__main__":
    result = my_first_llm_call("How important are observability and visualization tools for Artificial Intelligence?")
    print(result)

    # Flush pending traces
    opik.flush_tracker()
