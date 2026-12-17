# Meeting Transcript to GitHub Issues

An interview-oriented Python prototype that extracts grounded action items from a meeting transcript with Gemini, validates them using Pydantic, and creates GitHub issues only after explicit human approval.

## Start here: Jupyter Notebook

Open [Meeting_Transcript_GitHub_Issues.ipynb](Meeting_Transcript_GitHub_Issues.ipynb) in Jupyter or [Google Colab](https://colab.research.google.com/github/aditipise24/meeting-transcript-github-issues/blob/main/Meeting_Transcript_GitHub_Issues.ipynb). Run cells in order. The notebook includes native Gemini function calling, LangGraph orchestration, a simulated offline demonstration, six offline tests and baseline evaluation metrics. Live extraction and GitHub writes default to disabled. The standalone CLI below is an alternative and uses Gemini structured output rather than native function calling.

## CLI setup
Python 3.11+. Clone this repo, create a virtual environment, and install dependencies:
```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Set GEMINI_API_KEY, GEMINI_MODEL (a model available to your account), GITHUB_TOKEN (fine-grained token with Issues write access to the target repository), and GITHUB_REPO. Never commit credentials. Use a sandbox repository for demonstrations.

```sh
python app.py --meeting-id demo-001 --transcript examples/meeting.txt
python app.py --meeting-id demo-001 --transcript examples/meeting.txt --execute
python -m unittest discover -s tests -v
```

Default mode is preview only. Execute mode asks for approval for each issue. The repository is configured by the operator, never by the transcript. Owners are recorded as text rather than automatically assigned. Missing owners and dates remain null.

## Architecture
Transcript → Gemini structured output → Pydantic validation → source evidence check → human approval → SQLite reservation → GitHub REST API → audit state.

The LLM extracts only; deterministic Python controls the write operation. This is a gated workflow, not an autonomous tool-calling loop. SQLite uses a unique key based on repository, meeting ID, and normalized item title. A pending reservation is retained on uncertain failures to prevent automatic duplicate creation; reconcile with GitHub manually before clearing it. Title changes can create a new key. No claim of exactly-once distributed delivery is made.

## Limitations
Prototype uses a CLI and local SQLite. No live evaluation results are claimed. Production work: authenticated UI, durable shared state, reconciliation, secrets manager, transcript privacy controls, model evaluation using labeled transcripts, and monitoring. The model may misinterpret a real quotation even when the evidence check passes; human review remains necessary.
