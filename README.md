# Align Evals — Interrupt 2026 Workshop

This repo accompanies the **Interrupt 2026** workshop on aligning evals with LangSmith. It contains the datasets, judge prompts, and upload script for the workshop exercises (PII detection and hand-off accuracy).

## Getting started

### 1. Clone the repo

```bash
git clone https://github.com/langchain-ai/interrupt26-align-evals.git
cd interrupt26-align-evals
```

### 2. Set up your environment file

Copy the example env file and fill in your LangSmith API key:

```bash
cp example.env .env
```

Grab an API key from [smith.langchain.com](https://smith.langchain.com) (Settings → API Keys), then open `.env` in your editor and paste it as the value for `LANGSMITH_API_KEY`:

```bash
open -e .env   # macOS — or: code .env / vim .env / nano .env
```

### 3. Install `uv`

If you don't already have `uv` installed:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

See the [uv install docs](https://docs.astral.sh/uv/getting-started/installation/) for other platforms.

### 4. Upload the experiments

```bash
uv run upload_experiment.py
```

This will create the `interrupt-pii-detection` and `interrupt-handoff-accuracy` datasets in your LangSmith workspace and upload a starter experiment against each one. You'll use these as the starting point for the workshop exercises.
