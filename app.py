
import streamlit as st
import string
import random

# Page configuration
st.set_page_config(
    page_title="Hangman Game",
    page_icon="🎮",
    layout="wide"
)

# Read words from text file
with open("words.txt", "r") as file:
    words = [
        word.strip().upper()
        for word in file
        if word.strip()
    ]

# Initialize game
if "secret_word" not in st.session_state:
    st.session_state.secret_word = random.choice(words)

if "guessed_letters" not in st.session_state:
    st.session_state.guessed_letters = set()

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

# Game status
secret_word = st.session_state.secret_word
guessed = st.session_state.guessed_letters
attempts = st.session_state.attempts

won = all(letter in guessed for letter in secret_word)
lost = attempts >= 6

# Sidebar
st.sidebar.title("🎮 Hangman")
st.sidebar.subheader("How to Play")

st.sidebar.write("""
1. Guess the hidden word.
2. Select one letter at a time.
3. Every wrong guess costs one attempt.
4. Guess before attempts run out!
""")

st.sidebar.divider()
st.sidebar.subheader("Game Rules")
st.sidebar.write("Maximum mistakes: 6")
st.sidebar.write("Duplicate guesses are not allowed.")
st.sidebar.write("Duplicate guesses are not allowed.")


# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ECFDF5, #D1FAE5);
    color: #064E3B;
}

h1, h2, h3, p {
    color: #065F46;
}

.stButton > button {
    background-color: #A7F3D0;
    color: #064E3B;
    border-radius: 12px;
    border: 1px solid #6EE7B7;
    height: 48px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #6EE7B7;
    color: #064E3B;
    border: 1px solid #34D399;
}

.stProgress > div > div > div {
    background-color: #10B981;
}

.stAlert {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# Main page
st.title("🎯 Hangman Game")
st.write("Welcome! Let's guess the hidden word.")
st.divider()

col1, col2 = st.columns(2)

# Hangman drawing
stages = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
]

with col1:
    st.subheader("Hangman")
    st.code(stages[attempts])

    remaining = max(0, 6 - attempts)

    st.caption(f"You have {remaining} attempts remaining.")
    st.progress(remaining / 6)

# Hidden word
with col2:
    st.subheader("Guess the Word")

    display_word = " ".join(
        letter if letter in guessed else "_"
        for letter in secret_word
    )

    st.markdown(
        f"<h1 style='text-align:center;'>{display_word}</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
    f"""
    <div style="
        background-color: #FFF1E6;
        color: #9A3412;
        padding: 14px;
        border-radius: 12px;
        border: 1px solid #FDBA74;
        text-align: center;
        font-weight: bold;
    ">
        📘 Word Length: {len(secret_word)} Letters
    </div>
    """,
    unsafe_allow_html=True
    )

# Game result
if won:
    st.success("🎉 Congratulations! You won!")
    st.balloons()

elif lost:
    st.error(f"Game Over! The word was {secret_word}")

# Alphabet buttons
st.divider()
st.subheader("🎯 Choose Your Letter")

letters = string.ascii_uppercase

for start in range(0, 26, 9):
    row_letters = letters[start:start + 9]
    cols = st.columns(9)

    for col, letter in zip(cols, row_letters):
        with col:
            if st.button(
                letter,
                key=f"letter_{letter}",
                disabled=letter in guessed or won or lost
            ):
                guessed.add(letter)

                if letter not in secret_word:
                    st.session_state.attempts = min(
                        6,
                        st.session_state.attempts + 1
                    )

                st.rerun()

# Guessed letters
st.write("**Guessed Letters:**", ", ".join(sorted(guessed)) or "None")

# Restart game
if st.button("🔄 New Game"):
    st.session_state.secret_word = random.choice(words)
    st.session_state.guessed_letters = set()
    st.session_state.attempts = 0
    st.rerun()
