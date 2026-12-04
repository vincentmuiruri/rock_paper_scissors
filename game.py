"""Pure game rules. No Streamlit imports, so this file is easy to test."""

import random

CHOICES = {"Rock": "🪨", "Paper": "📄", "Scissors": "✂️"}
BEATS = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}


def computer_pick() -> str:
    return random.choice(list(CHOICES))


def decide_winner(user: str, computer: str) -> str:
    """Return 'user', 'computer' or 'tie'."""
    if user not in CHOICES or computer not in CHOICES:
        raise ValueError(f"Unknown move: {user!r} vs {computer!r}")
    if user == computer:
        return "tie"
    return "user" if BEATS[user] == computer else "computer"


def match_winner(user_score: int, computer_score: int, target: int) -> str | None:
    """Return the match winner, or None if still playing. target=0 means endless."""
    if target and user_score >= target:
        return "user"
    if target and computer_score >= target:
        return "computer"
    return None
