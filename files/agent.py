"""AI Tutor: an agent whose only job is teaching AI to beginners."""
import os
import sys

import anthropic
from dotenv import load_dotenv

from prompt import SYSTEM_PROMPT

load_dotenv()
MODEL = os.getenv("MODEL", "claude-sonnet-5-6")


def ask(client, history):
    """Send the conversation and return the tutor's reply."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=history,
    )
    return "".join(b.text for b in response.content if b.type == "text")


def main():
    if not os.getenv("ANTHROPIC_API_KEY"):
        sys.exit("Set ANTHROPIC_API_KEY in a .env file (see .env.example).")

    client = anthropic.Anthropic()
    history = []
    print("AI Tutor: Hi! What would you like to learn about AI? (type 'quit' to exit)")

    while True:
        try:
            text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if text.lower() in {"quit", "exit"}:
            break
        if not text:
            continue

        history.append({"role": "user", "content": text})
        try:
            reply = ask(client, history)
        except anthropic.APIError as error:
            history.pop()
            print(f"Request failed: {error}")
            continue
        history.append({"role": "assistant", "content": reply})
        print(f"\nAI Tutor: {reply}")

    print("\nGoodbye, keep learning!")


if __name__ == "__main__":
    main()
