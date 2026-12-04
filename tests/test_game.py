import pytest

from game import CHOICES, computer_pick, decide_winner, match_winner, win_streaks


@pytest.mark.parametrize(
    "user, computer, expected",
    [
        ("Rock", "Rock", "tie"),
        ("Rock", "Paper", "computer"),
        ("Rock", "Scissors", "user"),
        ("Paper", "Rock", "user"),
        ("Paper", "Paper", "tie"),
        ("Paper", "Scissors", "computer"),
        ("Scissors", "Rock", "computer"),
        ("Scissors", "Paper", "user"),
        ("Scissors", "Scissors", "tie"),
    ],
)
def test_decide_winner(user, computer, expected):
    assert decide_winner(user, computer) == expected


def test_unknown_move_rejected():
    with pytest.raises(ValueError):
        decide_winner("Lizard", "Rock")


def test_computer_pick_is_valid():
    assert all(computer_pick() in CHOICES for _ in range(100))


def test_match_winner():
    assert match_winner(3, 1, 3) == "user"
    assert match_winner(1, 3, 3) == "computer"
    assert match_winner(2, 2, 3) is None
    assert match_winner(50, 0, 0) is None  # endless


@pytest.mark.parametrize(
    "results, expected",
    [
        ([], (0, 0)),
        (["user", "user"], (2, 2)),
        (["user", "user", "computer", "user"], (1, 2)),
        (["user", "tie"], (0, 1)),
    ],
)
def test_win_streaks(results, expected):
    assert win_streaks(results) == expected
