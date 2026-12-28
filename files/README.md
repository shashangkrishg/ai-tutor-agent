# AI Tutor Agent

A small terminal agent that teaches AI basics to beginners: short lesson, quiz question, feedback.

## Setup

1. Install Python 3.9 or newer.
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your API key from https://platform.claude.com (API use is billed).
4. `python agent.py`

## Files

- `agent.py`: chat loop and API call
- `prompt.py`: the tutor's role and rules (edit this to change its behavior)
- `requirements.txt`: dependencies
- `.env.example`: template for your key. Never upload your real `.env`.
