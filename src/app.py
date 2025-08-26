import streamlit as st
import random

st.set_page_config(page_title="TalentScout Chatbot", page_icon="🤖")

# Candidate info dictionary
candidate = {}

# UI
st.title("🤖 TalentScout Hiring Assistant (Streamlit Version)")
st.write("Hello! I'm your hiring assistant. Let's get started.")

# Step 1: Collect Basic Information
candidate["name"] = st.text_input("What's your full name?")
candidate["email"] = st.text_input("Your email address?")
candidate["experience"] = st.number_input("Years of experience?", 0, 40, 0)
candidate["position"] = st.text_input("Desired position (e.g., Data Scientist, Web Developer)?")

# Step 2: Candidate Tech Stack
stack = st.text_input("What’s your primary tech stack? (e.g., Python, React, ML, Java)")

# Step 3: Generate Questions
questions = {
    "python": [
        "Explain the difference between deep copy and shallow copy in Python.",
        "What are Python decorators and when would you use them?",
        "How does Python manage memory?"
    ],
    "react": [
        "What are React hooks? Explain useState and useEffect.",
        "Difference between virtual DOM and real DOM?",
        "What is the purpose of Redux?"
    ],
    "ml": [
        "What is overfitting and how do you prevent it?",
        "Explain the bias-variance tradeoff.",
        "What’s the difference between supervised and unsupervised learning?"
    ],
    "java": [
        "What is JVM and how does it work?",
        "Explain the difference between abstraction and encapsulation.",
        "What are Java streams and how are they useful?"
    ]
}

if st.button("Generate Technical Questions"):
    st.subheader("📋 Candidate Information")
    for key, value in candidate.items():
        st.write(f"**{key.capitalize()}**: {value}")

    st.subheader("🧑‍💻 Technical Questions")
    tech = stack.lower()
    if tech in questions:
        qlist = random.sample(questions[tech], 2)
        for q in qlist:
            st.write(f"- {q}")
    else:
        st.write("Sorry, I don’t have specific questions for this stack yet.")
