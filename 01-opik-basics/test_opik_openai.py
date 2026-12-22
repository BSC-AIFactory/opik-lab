import os
import opik
from openai import OpenAI
from opik.integrations.openai import track_openai

if not os.environ.get("OPENAI_API_KEY"):
    raise ValueError(
        "OPENAI_API_KEY not found. Run in your terminal first:\n"
        'export OPENAI_API_KEY="sk-..."'
    )

client = track_openai(
    OpenAI(),
    project_name="opik-lab",
)

def ask_llm(question: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": question},
        ],
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    question = "How important are observability and evaluation tools for Artificial Intelligence?"
    answer = ask_llm(question)
    print("Response:\n", answer)

    opik.flush_tracker()
    print("\nDone. Check the 'opik-lab' project in Opik to inspect the trace.")