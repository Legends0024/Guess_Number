import streamlit as st
import random

st.title("Number Guessing Game")

# Initialize session state so the number doesn't change on every click
if 'value' not in st.session_state:
    st.session_state.value = random.randint(1, 100)
    st.session_state.count = 0

guess = st.number_input("Enter your guess:", min_value=1, max_value=100)

if st.button("Submit Guess"):
    st.session_state.count += 1
    if guess < st.session_state.value:
        st.write("Too low!")
    elif guess > st.session_state.value:
        st.write("Too high!")
    else:
        st.success(f"Congratulations! You guessed it in {st.session_state.count} tries.")