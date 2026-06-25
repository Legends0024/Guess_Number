import streamlit as st
import random

# Page configuration for a professional look
st.set_page_config(page_title="Guess the Number!", page_icon="🎯")

# Custom CSS to make it pop
st.markdown("""
    <style>
    .stMetric { background-color: #262730; padding: 15px; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎯 Number Guessing Game")
st.subheader("Can you guess the secret number?")

# Initialize session state
if 'value' not in st.session_state:
    st.session_state.value = random.randint(1, 100)
    st.session_state.count = 0
    st.session_state.game_over = False

# Sidebar for controls
with st.sidebar:
    st.header("Game Info")
    st.write("Rules: Guess the number between 1 and 100.")
    if st.button("Reset Game"):
        st.session_state.value = random.randint(1, 100)
        st.session_state.count = 0
        st.session_state.game_over = False
        st.rerun()

# Layout: Columns
col1, col2 = st.columns([2, 1])

with col1:
    guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

with col2:
    st.write("") # Spacer
    st.write("") # Spacer
    submit = st.button("Submit Guess", disabled=st.session_state.game_over)

# Game Logic
if submit and not st.session_state.game_over:
    st.session_state.count += 1
    if guess < st.session_state.value:
        st.warning("Too low! Try again.")
    elif guess > st.session_state.value:
        st.error("Too high! Try again.")
    else:
        st.success(f"🎉 Congratulations! You guessed it in {st.session_state.count} tries.")
        st.balloons() # The "cool" animation
        st.session_state.game_over = True

# Display attempt count
st.metric("Attempts", st.session_state.count)