"""
CSC-128 Assignment 2: Streamlit interface for the appointment bot
Archit Dubey

Run:  streamlit run appointment_bot.py
"""
import streamlit as st

from flow import GREETING, handle, new_state


def main():
    st.title("Campus Appointment Bot")
    st.caption("You are chatting with an automated assistant, not a person.")

    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "assistant", "content": GREETING}]

    if "convo" not in st.session_state:
        st.session_state.convo = new_state()

    with st.sidebar:
        st.write("Stage:", st.session_state.convo["stage"])
        st.write("Department:", st.session_state.convo["department"])
        st.write("Slot:", st.session_state.convo["slot"])

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_text = st.chat_input("Type your message")

    if user_text:
        st.session_state.messages.append({"role": "user", "content": user_text})
        reply, updated = handle(user_text, st.session_state.convo)
        st.session_state.convo = updated
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()


if __name__ == "__main__":
    main()