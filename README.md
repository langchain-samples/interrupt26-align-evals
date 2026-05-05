# Align Evals — Interrupt 2026 Workshop

This repo accompanies the **Interrupt 2026** workshop on aligning evals with LangSmith. It contains the datasets, judge prompts, and upload script for the workshop exercises (PII detection and hand-off accuracy).

> **Note for live workshop attendees:** If you're attending the **live** Interrupt 2026 workshop in-person, **do not** follow the setup steps below. You'll be added to a separate workshop organization on the day, with the data in this repo pre-seeded for you. These instructions are intended only for those following the **pre-recorded** version of the workshop.

## Getting started

### 1. Clone the repo

```bash
git clone https://github.com/langchain-samples/interrupt26-align-evals.git
cd interrupt26-align-evals
```

### 2. Set up your environment file

Copy the example env file and fill in your LangSmith API key:

```bash
cp example.env .env
```

Grab an API key from [smith.langchain.com](https://smith.langchain.com) (Settings → API Keys), then open `.env` in your editor and paste it as the value for `LANGSMITH_API_KEY`:

```bash
nano .env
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
