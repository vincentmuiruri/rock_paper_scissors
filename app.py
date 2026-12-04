"""Rock, Paper, Scissors - run with:  streamlit run app.py"""

import random

import streamlit as st

from game import CHOICES, computer_pick, decide_winner, match_winner

st.set_page_config(page_title="Rock, Paper, Scissors", page_icon="🪨", layout="centered")

TARGETS = {"First to 3": 3, "First to 5": 5, "First to 10": 10, "Endless": 0}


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

st.title("🪨 📄 ✂️ Rock, Paper, Scissors")
st.write("Challenge the computer! Pick a move to play a round.")

mode = st.selectbox(
    "Match length (changing it restarts the game)", list(TARGETS), index=1, on_change=reset_game
)
scores = st.session_state.scores
winner = match_winner(scores["user"], scores["computer"], TARGETS[mode])

st.markdown("### Scoreboard")
c1, c2, c3 = st.columns(3)
c1.metric("👤 Player", scores["user"])
c2.metric("🤖 Computer", scores["computer"])
c3.metric("🤝 Ties", scores["tie"])

st.divider()
st.markdown("#### Make your move:")
for column, (choice, emoji) in zip(st.columns(3), CHOICES.items()):
    column.button(
        f"{emoji} {choice}",
        on_click=play_round,
        args=(choice,),
        disabled=winner is not None,
        width="stretch",
    )

if st.session_state.history:
    last = st.session_state.history[-1]
    left, right = st.columns(2)
    left.metric("Your choice", f"{CHOICES[last['You']]} {last['You']}")
    right.metric("Computer's choice", f"{CHOICES[last['Computer']]} {last['Computer']}")

    if last["Winner"] == "You":
        st.success("🎉 You win this round!")
    elif last["Winner"] == "Computer":
        st.error("🤖 Computer wins this round!")
    else:
        st.info("🤝 It's a tie!")

    # Animate only right after a move, not on every other redraw.
    if st.session_state.pop("just_played", False) and last["Winner"] != "Tie":
        winning_move = last["You"] if last["Winner"] == "You" else last["Computer"]
        falling_emojis(CHOICES[winning_move], last["Round"])

if winner == "user":
    st.balloons()
    st.success("🏆 You won the match! Press Reset to play again.")
elif winner == "computer":
    st.warning("💻 The computer won the match. Press Reset for a rematch.")

if st.session_state.history:
    with st.expander("Round history"):
        st.dataframe(st.session_state.history[::-1], hide_index=True, width="stretch")

st.divider()
st.button("Reset Game", type="primary", on_click=reset_game)
