
import streamlit as st
import g4f

st.set_page_config(
    page_title="GPT4Free AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 GPT4Free AI")
st.caption("Powered by g4f | KiloCode")

# Initialize chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("GPT4Free")
    provider_name = "KiloCode"
    model = st.selectbox(
        "Select Model",
        ["kilo-auto/free"]
    )

    st.caption("Provider: KiloCode")

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Display conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Message GPT4Free...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                provider = getattr(g4f.Provider, provider_name)

                response = g4f.ChatCompletion.create(
                    model=model,
                    provider=provider,
                    messages=st.session_state.messages,
                    stream=False
                )

                answer = str(response)

            except Exception as e:
                answer = (
                    f"**Provider Error**\n\n"
                    f"`{type(e).__name__}: {e}`"
                )

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
  
