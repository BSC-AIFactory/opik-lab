# Opik Lab

A hands-on playground for exploring Opik, LLM observability, tracing, evaluation, and experimentation with different LLM providers.

## Learning roadmap

1. **Opik basics**: Configuration, projects, traces, and spans.
2. **LLM integrations**: OpenAI, Anthropic, Gemini, Mistral, and Ollama.
3. **Evaluations**: Response evaluation, metrics, and LLM-as-a-Judge.

This hands-on activity does not take into consideration Prompt Engineering, RAG Observability, or Agent Observability

## Getting started

### Prerequisites

- Python 3.10 or later
- An Opik Cloud account
- An OpenAI or Gemini API key to demonstrate a real-world LLM integration

### 1. Install dependencies

Create a virtual environment and install the requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install openai
```

The `openai` package is required by `test_opik_openai.py`.

### 2. Configure Opik

Opik Cloud is the easiest setup option. Create an account at [Comet Opik](https://www.comet.com/opik), then find your workspace and API key in [Comet API settings](https://www.comet.com/api/my/settings/).

A workspace groups available projects. A project organizes traces and metrics for a specific application. You can also run a local Opik instance by following the [Opik repository installation guide](https://github.com/comet-ml/opik).

Configure the connection from the terminal:

```bash
opik configure
```

Select `Opik Cloud` at the prompt and enter your API key and workspace name.

### 3. Run the examples

All examples use the `opik-lab` project.

After running the examples, open the project URL printed by Opik or sign in to [Comet Opik](https://www.comet.com/opik). In the `opik-lab` project, inspect:

- Trace inputs and outputs
- Execution duration and status
- Model and provider metadata
- Token usage and estimated cost
- Error details and exception traces
- Project-level metrics

#### Example1:  Basic trace
```python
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
```

Run [01-opik-basics/first_trace.py](01-opik-basics/first_trace.py):

```bash
python 01-opik-basics/first_trace.py
```

This example records function inputs and outputs with `@opik.track` and flushes pending traces before the process exits.

![Trace](./img/trace_opik.png)

#### Example2: Error trace

Simulate an LLM connection failure and verify that Opik records the exception:

```bash
python 01-opik-basics/test_opik_error.py
```

The script in [01-opik-basics/test_opik_error.py](01-opik-basics/test_opik_error.py) catches the error locally and flushes the failed trace to Opik.

![Error](./img/error_opik.png)

#### Example3. Cost trace

Record model, provider, and token usage metadata for a simulated response:

```bash
python 01-opik-basics/test_opik_cost.py
```

The script in [01-opik-basics/test_opik_cost.py](01-opik-basics/test_opik_cost.py) uses `opik_context.update_current_span()` so Opik can calculate the estimated cost.

![Cost](./img/cost_opik.png)

#### LLM integration

Export an OpenAI API key for the current terminal session:

```bash
export OPENAI_API_KEY="your-openai-api-key"
```

Then run [01-opik-basics/test_opik_openai.py](01-opik-basics/test_opik_openai.py):

```bash
python 01-opik-basics/test_opik_openai.py
```

This script wraps the OpenAI client with `track_openai` to capture prompts, responses, model metadata, token usage, and cost automatically.

### 3. Design Your Own Evaluation System

1. Upload the `datasets/ragas-golden-dataset.csv` dataset to Opik Cloud.
2. Open the dataset in the web interface and read two or three rows. Identify the question, context, and expected answer.

![Dataset](./img/01-datasets.png)
![Dataset](./img/02-datasets.png)
![Dataset](./img/03-datasets.png)


## 3.1.  Build a new experiment that performs an evaluation without requiring an LLM.

`LevenshteinRatio` is a deterministic metric that does not use an LLM or require an API key. It measures the textual similarity between the model response (`output`) and the expected answer (`reference`).

It returns a value from 0.0 for completely different texts to 1.0 for identical texts. The score is calculated using the Levenshtein edit distance: the number of characters that must be inserted, deleted, or changed to convert one text into the other.

Review the script `01-opik-basics/test_opik_levenshtein.py` and run it.

```python
python 01-opik-basics/test_opik_levenshtein.py
```

The execution output should look similar to this:

```bash
% python 01-opik-basics/test_opik_levenshtein.py

OPIK: Deprecation warning for POST https://www.comet.com/opik/api/v1/private/datasets/retrieve: Dataset 'ragas-golden-dataset_2026-12-22' was found via workspace-wide search. In a future version, you will need to specify the project explicitly.

OPIK: The `project_name` parameter of `evaluate()` is deprecated and will be removed in a future version. The dataset's project ('opik-lab') will be used instead of the provided value ('opik-lab').

Evaluation (there might be a delay before the first items are processed): 0%| | 0/12

OPIK: Started logging traces to the "opik-lab" project at https://www.comet.com/opik/api/v1/session/redirect/projects/?trace_id=01a29b05-a984-7288-9015-f5466e39ea38&path=aHR0cHM6Ly93d3cuY29tZXQuY29tL29waWsvYXBpLw==.

Evaluation: 8%|▌ | 1/12 [00:02<00:23, 2.11s/it, levenshtein_ratio_metric=0.1228]

OPIK: Started logging traces to the "opik-lab" project at https://www.comet.com/opik/api/v1/session/redirect/projects/?trace_id=01a29b05-a984-7051-94aa-80c5b10449f5&path=aHR0cHM6Ly93d3cuY29tZXQuY29tL29waWsvYXBpLw==.

Evaluation: 50%|███ | 6/12 [00:02<00:02, 2.84it/s, levenshtein_ratio_metric=0.1304]

╭─ ragas-golden-dataset_2026-12-22 (12 samples) ─╮
│                                                │
│ Total time:        00:00:02                    │
│ Number of samples: 12                          │
│                                                │
│ levenshtein_ratio_metric: 0.1797 (avg)         │
│                                                │
╰────────────────────────────────────────────────╯
```

The details of this experiment can be viewed in the Opik web interface:

![Experiment](./img/01-experiment.png)
![Experiment](./img/02-experiment.png)
![Experiment](./img/03-experiment.png)

## 3.1.  Create a new LLM-as-a-Judge experiment

In Opik, an **LLM-as-a-Judge** example passes an evaluation metric to `evaluate()`. This metric uses a language model (the *judge*) to assess the generated response (`output`) against semantic criteria, such as whether it adequately answers the question or contains unsupported claims.

This approach differs from `LevenshteinRatio`, which evaluates similarity by comparing the exact characters in two strings.

A practical example is provided in `test_opik_llm_judge.py`, which uses two built-in Opik evaluation metrics:

- **AnswerRelevance** assesses whether the response is relevant to the question and provides a useful answer.
- **Hallucination** checks whether the response contains claims that are unsupported by the provided context.

What you will see in Opik, the key difference from `LevenshteinRatio`

When you open `exp-llm-judge-demo` in the Experiments tab:

- `answer_relevance` returns a score from 0.0 to 1.0. A higher score indicates a more relevant answer.
- `hallucination` returns a score from 0.0 to 1.0. 0.0 means no hallucinations were detected, while 1.0 means the judge detected invented information.
- The `reason` field contains the judge model's textual explanation of its score. Hover over or open each row to view it.

If you are using an API key from Google's free tier, you must replace the API_KEY placeholder with your actual API key and follow these steps

```python
export GEMINI_API_KEY="###_API_KEY_###"
```

Install the dependencies for the google-genai SDK.

```bash
pip install litellm google-genai
```

Run the evaluation script:

```bash
python  01-opik-basics/test_opik_llm_judge.pygoogle-genai
```

An example of the execution output would look something like this:

```text
% python 01-opik-basics/test_opik_llm_judge.py
OPIK: Deprecation warning for POST https://www.comet.com/opik/api/v1/private/datasets/retrieve: Dataset 'ragas-golden-dataset_2026-12-22' was found via workspace-wide search. In a future version, you will need to specify the project explicitly.
OPIK: The `project_name` parameter of `evaluate()` is deprecated and will be removed in a future version. The dataset's project ('opik-lab') will be used instead of the provided value ('opik-lab').
Evaluation (there might be a delay before the first items are processed):   0%| | 0/12 [00:0OPIK: Started logging traces to the "opik-lab" project at https://www.comet.com/opik/api/v1/session/redirect/projects/?trace_id=01a29d26-7232-7e02-bce6-59eab8cee1f8&path=aHR0cHM6Ly93d3cuY29tZXQuY29tL29waWsvYXBpLw==.
Evaluation:  92%|▉| 11/12 [00:15<00:01,  1.43s/it, answer_relevance_metric=0.0167, hallucina
╭─ ragas-golden-dataset_2026-12-22 (12 samples) ─╮
│                                                │
│ Total time:        00:00:15                    │
│ Number of samples: 12                          │
│                                                │
│ answer_relevance_metric: 0.0167 (avg)          │
│ hallucination_metric: 1.0000 (avg)             │
│                                                │
╰────────────────────────────────────────────────╯
Uploading results to Opik ... 
View the results in your Opik dashboard.
Done. Check the Experiments tab in Opik to see the scores and reasoning.
```

![Evaluate](./img/01-evaluate.png)

Evaluation details for a single row:
![Evaluate](./img/02-evaluate.png)


answer_relevance_metric (score=0): 
"The output completely misses the user's request regarding IEEE publications on LLM integration for decision-making and multi-agent systems, and instead discusses AI observability tools, rendering it completely irrelevant."


hallucination_metric (score=1)
"The output discusses AI observability tools, latency, token costs, and hallucinations, which are completely absent from the provided context.
The output fails to answer the input question regarding recent IEEE publications on large language models, decision-making, and multi-agent systems."


### What happened?

1. **The dataset** asks about *recent IEEE publications on the integration of LLMs for decision-making and multi-agent systems*.
2. **The test script** still contained the hardcoded text (`simulated_output`), which stated: *"AI observability tools are essential for tracking latency, token costs, and detecting hallucinations..."*.
3. **The judge's verdict:**
   - **`answer_relevance_metric` = `0`** (Irrelevant): it detected that the response had nothing to do with the question.
   - **`hallucination_metric` = `1`** (Hallucination detected): remember that in Opik, **`1` means hallucination / content unsupported by the context**, while **`0` means faithful to the context**. Since the text discussed observability, latency, and costs — topics that were not present in `reference_contexts` — the judge correctly flagged it as fabricated.


The following error may occur:
"
You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 5, model: gemini-3.8-flash, description: Generate content requests per minute limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 42.844780533s.""

If this occurs, you have several options:

1. Use lighter models
2. Use only one metric per run to reduce the number of API calls.
3. Use a different API key or provider with sufficient quota.
4. Use Ollama if suitable hardware is available.

### Deactivate the virtual environment

When you finish working, deactivate the environment:

```bash
deactivate
```
