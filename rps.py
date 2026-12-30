
import streamlit as st
import random

# Welcome user to the game
st.title("✊ Rock, Paper, Scissors ✌️")
st.subheader("Welcome to my game!")
st.write("Play 5 rounds against the computer!")

# Make a list of options
options = ["rock", "paper", "scissors"]

# Initialize scores
if "botscore" not in st.session_state:
    st.session_state.botscore = 0

if "yourscore" not in st.session_state:
    st.session_state.yourscore = 0

if "rounds" not in st.session_state:
    st.session_state.rounds = 0

if "result" not in st.session_state:
    st.session_state.result = "Choose rock, paper, or scissors!"

if "bot" not in st.session_state:
    st.session_state.bot = ""

# Game function
def play(user):

    bot = random.choice(options)

    # Check for tie
    if bot == user:
        st.session_state.result = "It's a tie in this round!"

    elif user == "rock":
        if bot == "paper":
            st.session_state.botscore += 1
            st.session_state.result = "Bot won this round!"
        else:
            st.session_state.yourscore += 1
            st.session_state.result = "You win this round!"

    elif user == "paper":
        if bot == "scissors":
            st.session_state.botscore += 1
            st.session_state.result = "Bot won this round!"
        else:
            st.session_state.yourscore += 1
            st.session_state.result = "You win this round!"

    elif user == "scissors":
        if bot == "rock":
            st.session_state.botscore += 1
            st.session_state.result = "Bot won this round!"
        else:
            st.session_state.yourscore += 1
            st.session_state.result = "You win this round!"

    st.session_state.bot = bot
    st.session_state.rounds += 1


# Display scores
st.divider()

col1, col2 = st.columns(2)

with col1:
    st.metric("Your Score", st.session_state.yourscore)

with col2:
    st.metric("Bot Score", st.session_state.botscore)

# Display round
if st.session_state.rounds < 5:
    st.subheader(f"Round {st.session_state.rounds + 1} of 5")

    st.write("What do you want to choose?")

    # Choice buttons
    col1, col2, col3 = st.columns(3)

    with col1:
        st.button(
            "✊ Rock",
            on_click=play,
            args=("rock",),
            use_container_width=True
        )

    with col2:
        st.button(
            "✋ Paper",
            on_click=play,
            args=("paper",),
            use_container_width=True
        )

    with col3:
        st.button(
            "✌️ Scissors",
            on_click=play,
            args=("scissors",),
            use_container_width=True
        )

    st.info(st.session_state.result)

    if st.session_state.bot:
        st.write("The bot chose:", st.session_state.bot)

else:
    st.subheader("🏆 GAME OVER!")

    st.write(st.session_state.result)

    if st.session_state.yourscore > st.session_state.botscore:
        st.success("You win this tournament!!!!")

    elif st.session_state.yourscore < st.session_state.botscore:
        st.error("Bot won this tournament!!!!")

    else:
        st.info("It's a tie!!")


# Restart game
if st.button("🔄 Play Again"):
    st.session_state.botscore = 0
    st.session_state.yourscore = 0
    st.session_state.rounds = 0
    st.session_state.result = "Choose rock, paper, or scissors!"
    st.session_state.bot = ""
    st.rerun()
