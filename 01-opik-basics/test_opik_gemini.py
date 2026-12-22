## 

import os
import opik
from openai import OpenAI
from opik.integrations.openai import track_openai

# Wrap the OpenAI client with Opik to automatically log tokens, model, and cost
client = track_openai(
    OpenAI(api_key=os.environ.get("GEMINI_API_KEY")),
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
    question = "How important are observability and visualization tools for Artificial Intelligence?"
    answer = ask_llm(question)
    print(answer)

    # Ensure traces are sent before the script exits
    opik.flush_tracker()