import streamlit as st

st.title("💬 Simple Chatbot")

def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input in ["hi", "hello", "hey"]:
        return "Hello! 😊 How can I help you?"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😄"

    elif "your name" in user_input:
        return "I'm a simple rule-based chatbot 🤖"

    elif "joke" in user_input:
        return "Why did the computer go to the doctor? Because it caught a virus! 😂"

    elif user_input in ["bye", "goodbye"]:
        return "Goodbye! Have a nice day 👋"

    else:
        return "Sorry, I didn't understand that."

user_input = st.text_input("You:")

if user_input:
    response = chatbot_response(user_input)
    st.text_area("Chatbot:", value=response, height=100)
