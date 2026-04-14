import streamlit as st
import random

# ------------------ WORD DATA ------------------
categories = {
    "economics": ["inflation", "deflation", "recession", "demand", "supply", "scarcity",
                  "equilibrium", "monopoly", "competition", "subsidy", "tariff", "trade",
                  "gdp", "poverty", "wealth", "growth", "market", "currency", "export", "import"],

    "banking": ["bank", "deposit", "withdrawal", "interest", "savings", "account",
                "cheque", "credit", "debit", "loan", "mortgage", "balance",
                "transaction", "cash", "vault", "branch", "finance", "payment"],

    "investment": ["stock", "bond", "equity", "dividend", "portfolio", "capital",
                   "profit", "loss", "return", "shares", "investor", "fund",
                   "risk", "asset", "liability", "mutual", "venture", "trading"],

    "business": ["revenue", "expense", "budget", "income", "salary", "wages",
                 "taxation", "invoice", "audit", "profitability", "strategy", "startup",
                 "enterprise", "commerce", "consumer", "producer", "branding", "management"],

    "accounting": ["ledger", "journal", "balance", "creditor", "debtor", "invoice",
                   "receipt", "assets", "equity", "capital", "depreciation", "amortization",
                   "bookkeeping", "statement", "expense", "income", "cashflow", "payable"],

    "financial_markets": ["nasdaq", "dowjones", "bull", "bear", "volatility", "liquidity",
                          "broker", "exchange", "commodity", "futures", "options", "securities",
                          "hedging", "speculation", "derivative", "marketcap", "valuation", "index"]
}

# ------------------ INIT SESSION STATE ------------------
if "word" not in st.session_state:
    category = random.choice(list(categories.keys()))
    word = random.choice(categories[category]).lower()

    st.session_state.word = word
    st.session_state.category = category
    st.session_state.guessed = []
    st.session_state.attempts = len(word) * 2
    st.session_state.game_over = False


word = st.session_state.word
guessed = st.session_state.guessed
attempts = st.session_state.attempts

# ------------------ UI ------------------
st.title("💰 Finance & Economics Hangman")
st.write(f"📚 Category: **{st.session_state.category.replace('_',' ').title()}**")

# Display word
display = " ".join([letter if letter in guessed else "_" for letter in word])
st.subheader(display)

st.write(f"❌ Attempts left: **{attempts}**")
st.write(f"📌 Guessed letters: {' '.join(guessed) if guessed else 'None'}")

# ------------------ INPUT ------------------
guess = st.text_input("Guess a letter").lower()

if st.button("Submit Guess") and not st.session_state.game_over:

    if guess == "":
        st.warning("Please enter a letter")

    elif len(guess) != 1 or not guess.isalpha():
        st.warning("Enter ONLY one letter")

    elif guess in guessed:
        st.info("You already guessed that letter")

    else:
        st.session_state.guessed.append(guess)

        if guess not in word:
            st.session_state.attempts -= 1
            st.error("Wrong guess!")
        else:
            st.success("Good guess!")

    # win condition
    if all(letter in st.session_state.guessed for letter in word):
        st.success(f"🎉 You won! The word was: {word}")
        st.session_state.game_over = True

    # lose condition
    if st.session_state.attempts <= 0:
        st.error(f"💀 Game Over! The word was: {word}")
        st.session_state.game_over = True

# ------------------ RESET ------------------
if st.button("Restart Game"):
    del st.session_state.word
    st.rerun()
