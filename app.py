import os
import json
import streamlit as st
from groq import Groq, AuthenticationError, RateLimitError, APIConnectionError, APITimeoutError, APIStatusError

st.set_page_config(page_title="LLM Chat Studio", page_icon="💬", layout="wide")
st.title("💬 LLM Chat Studio")
st.caption("AI chat application built with Python, Streamlit and the Groq API.")

MODEL_DEFAULT = "llama-3.3-70b-versatile"

if "messages" not in st.session_state:
    st.session_state.messages = []
if "tokens" not in st.session_state:
    st.session_state.tokens = 0

with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input("Groq API key", value=os.getenv("GROQ_API_KEY", ""), type="password")
    model = st.text_input("Model ID", value=MODEL_DEFAULT)
    instructions = st.text_area(
        "Custom instructions",
        value="You are a helpful, clear and friendly AI assistant.",
        height=120
    )
    temperature = st.slider("Creativity (temperature)", 0.0, 2.0, 0.7, 0.1)
    max_tokens = st.slider("Maximum response tokens", 128, 4096, 1024, 128)
    history_limit = st.slider("Previous messages to send", 2, 30, 12, 2)
    json_mode = st.checkbox("Request JSON response")
    st.metric("Tokens used this session", st.session_state.tokens)

    if st.button("🧹 Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.tokens = 0
        st.rerun()

    if st.session_state.messages:
        st.download_button(
            "⬇️ Export chat as JSON",
            data=json.dumps(st.session_state.messages, ensure_ascii=False, indent=2),
            file_name="chat_history.json",
            mime="application/json",
            use_container_width=True
        )

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Type your message...")
if prompt:
    if not api_key.strip():
        st.error("Enter your Groq API key in the sidebar.")
        st.stop()
    if not model.strip():
        st.error("Enter a model ID.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    request_messages = [{"role": "system", "content": instructions or "You are a helpful assistant."}]
    request_messages.extend(st.session_state.messages[-history_limit:])

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                client = Groq(api_key=api_key.strip(), timeout=45.0, max_retries=2)
                params = {
                    "model": model.strip(),
                    "messages": request_messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens
                }
                if json_mode:
                    params["response_format"] = {"type": "json_object"}
                    params["messages"][-1]["content"] += "\nReturn a valid JSON object only."

                result = client.chat.completions.create(**params)
                answer = result.choices[0].message.content or "(Empty response)"
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})

                if result.usage:
                    used = result.usage.total_tokens or 0
                    st.session_state.tokens += used
                    st.caption(f"Tokens — prompt: {result.usage.prompt_tokens}, response: {result.usage.completion_tokens}, total: {used}")

            except AuthenticationError:
                st.error("Authentication failed. Check your API key.")
            except RateLimitError:
                st.error("Rate limit reached. Wait a little and try again.")
            except (APIConnectionError, APITimeoutError):
                st.error("Connection problem. Check your internet and retry.")
            except APIStatusError as exc:
                st.error(f"API error (HTTP {exc.status_code}). Check the model ID and API settings.")
            except Exception as exc:
                st.error(f"Unexpected error: {type(exc).__name__}: {exc}")

st.caption("Tip: Shorter chat history and lower response-token limits can help manage token usage.")
