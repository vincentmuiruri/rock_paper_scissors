"""Rock, Paper, Scissors - run with:  streamlit run app.py"""

import random
from pathlib import Path

import streamlit as st

from game import CHOICES, computer_pick, decide_winner, match_winner, win_streaks

LOGO = str(Path(__file__).parent / "assets" / "andri$tore_logo.svg.png")

st.set_page_config(page_title="Rock, Paper, Scissors", page_icon=LOGO, layout="centered")

TARGETS = {"First to 3": 3, "First to 5": 5, "First to 10": 10, "Endless": 0}

# Streamlit adds the class "st-key-<key>" to keyed elements, so these rules only touch the move buttons.
STYLES = """
<style>
.st-key-moves { flex-wrap: nowrap !important; }
.st-key-moves > div { flex: 1 1 0 !important; min-width: 0 !important; }
.st-key-moves button { min-height: 7.5rem; padding-left: 0.25rem; padding-right: 0.25rem; }
.st-key-moves button p { display: block; font-size: 1rem; font-weight: 600; }
.st-key-moves button p::first-line { font-size: 3.2rem; line-height: 1.4; }
.result-card { border: 2px solid; border-radius: 1rem; padding: 1rem; text-align: center; }
.result-card.user { border-color: #21a35b; background: rgba(33, 163, 91, 0.12); }
.result-card.computer { border-color: #e5484d; background: rgba(229, 72, 77, 0.12); }
.result-card.tie { border-color: #3b82f6; background: rgba(59, 130, 246, 0.12); }
.result-card .headline { font-size: 1.5rem; font-weight: 700; }
.result-card .moves { display: flex; justify-content: center; align-items: center; gap: 1.5rem; }
.result-card .emoji { font-size: 2.8rem; }
</style>
"""

HEADLINES = {
    "user": "🎉 You win this round!",
    "computer": "🤖 Computer wins this round!",
    "tie": "🤝 It's a tie!",
}


def reset_game():
    st.session_state.scores = {"user": 0, "computer": 0, "tie": 0}
    st.session_state.history = []


# Button callbacks run BEFORE the page redraws, so the scoreboard is never one round behind.
def play_round(user_choice):
    computer_choice = computer_pick()
    result = decide_winner(user_choice, computer_choice)
    st.session_state.scores[result] += 1
    st.session_state.history.append(
        {
            "Round": len(st.session_state.history) + 1,
            "You": user_choice,
            "Computer": computer_choice,
            "Winner": {"user": "You", "computer": "Computer", "tie": "Tie"}[result],
        }
    )
    st.session_state.just_played = True


def result_card(last, result):
    """One card with both moves and the outcome. It stays side by side on phones."""
    moves = "".join(
        f'<div><div class="emoji">{CHOICES[last[who]]}</div>{label}: {last[who]}</div>'
        for who, label in (("You", "You"), ("Computer", "Computer"))
    )
    st.html(
        f'<div class="result-card {result}"><div class="headline">{HEADLINES[result]}</div>'
        f'<div class="moves">{moves}</div></div>'
    )


def falling_emojis(emoji, round_number):
    """Falling objects, inspired by the falling rocks in the Pygame script."""
    name = f"fall{round_number}"  # a new name each round makes the animation replay
    drops = "".join(
        f'<span style="position:fixed;top:-60px;left:{random.randint(0, 95)}vw;'
        f"font-size:40px;pointer-events:none;z-index:999;"
        f'animation:{name} 1.8s linear {i * 0.12:.2f}s forwards">{emoji}</span>'
        for i in range(12)
    )
    st.markdown(
        f"<style>@keyframes {name}{{to{{transform:translateY(110vh)}}}}</style>{drops}",
        unsafe_allow_html=True,
    )


if "scores" not in st.session_state:
    reset_game()

st.html(STYLES)

with st.sidebar:
    st.header("Settings")
    mode = st.selectbox("Match length", list(TARGETS), index=1, on_change=reset_game)
    st.caption("Changing the match length restarts the game.")
    st.button("Reset Game", type="primary", on_click=reset_game, width="stretch")

with st.container(horizontal_alignment="center"):
    st.image(LOGO, width=140)

st.title("Rock, Paper, Scissors", text_alignment="center")
st.markdown("Challenge the computer! Pick a move to play a round.", text_alignment="center")

target = TARGETS[mode]
scores = st.session_state.scores
history = st.session_state.history
winner = match_winner(scores["user"], scores["computer"], target)

# A horizontal container keeps the three buttons in a row on narrow screens.
with st.container(horizontal=True, key="moves"):
    for choice, emoji in CHOICES.items():
        st.button(
            f"{emoji}  \n{choice}",
            key=f"move_{choice}",
            on_click=play_round,
            args=(choice,),
            disabled=winner is not None,
            width="stretch",
        )

RESULT_KEYS = {"You": "user", "Computer": "computer", "Tie": "tie"}

if history:
    last = history[-1]
    result_card(last, RESULT_KEYS[last["Winner"]])

if winner:
    if winner == "user":
        st.success("🏆 You won the match!")
    else:
        st.warning("💻 The computer won the match.")
    # Also here because the sidebar is hidden by default on phones.
    st.button("Play again", type="primary", on_click=reset_game, width="stretch")

st.markdown("### Scoreboard")
with st.container(horizontal=True):
    st.metric("👤 Player", scores["user"])
    st.metric("🤖 Computer", scores["computer"])
    st.metric("🤝 Ties", scores["tie"])

if target:
    for label, key in (("👤 Player", "user"), ("🤖 Computer", "computer")):
        st.progress(min(scores[key] / target, 1.0), text=f"{label}: {scores[key]} of {target}")

current_streak, best_streak = win_streaks([RESULT_KEYS[r["Winner"]] for r in history])
with st.container(horizontal=True):
    st.metric("🔥 Current win streak", current_streak)
    st.metric("⭐ Best win streak", best_streak)

if history:
    with st.expander("Round history"):
        st.dataframe(history[::-1], hide_index=True, width="stretch")

# Animate only right after a move, not on every other redraw.
if st.session_state.pop("just_played", False):
    if history[-1]["Winner"] != "Tie":
        last = history[-1]
        winning_move = last["You"] if last["Winner"] == "You" else last["Computer"]
        falling_emojis(CHOICES[winning_move], last["Round"])
    if winner == "user":
        st.balloons()

# st.html keeps the "$" literal (Markdown can read it as the start of a math formula).
st.html(
    '<div style="text-align:center;opacity:0.65;font-size:0.9rem;margin-top:2rem">'
    "Powered by <strong>Andri$tore</strong></div>"
)
