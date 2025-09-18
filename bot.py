import streamlit as st 
import getpass
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(override=True)
if "GOOGLE_API_KEY" not in os.environ:
    os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter your Google AI API key: ")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)

glossy_style = """
<style>
.glossy-text {
    font-size: 3rem;
    font-weight: bold;
    background: linear-gradient(45deg, #ff6b6b, #4ecdc4, #45b7d1);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    padding: 10px;
}
</style>
"""

st.markdown(glossy_style, unsafe_allow_html=True)
st.markdown('<div class="glossy-text">My Fancy Translator Bot</div>', unsafe_allow_html=True)
st.success("This bot will translate your text in Hindi")

prompt = st.chat_input("Say something...")

# First, check if the prompt is personal data
moderation_messages = [
    (
        "system",
        "You are a personal data moderator. You should analyse the user data and give the response "
        "in true or false. If the data is personal, give the response as 'True', otherwise 'False'."
    ),
    ("human", f"{prompt}"),
]

# Then, if not personal, translate to Hindi
translation_messages = [
    (
        "system",
        "You are a fantastic AI chat bot. You should chat with humans (user). "
        "Act as their assistant who helps them translate their data into Hindi. Only translated text is "
        "allowed, nothing else. Strictly follow this rule."
    ),
    ("human", f"{prompt}"),
]

if prompt:
    with st.chat_message("user"):
        st.write(prompt)
    # Check moderation
    mod_result = llm.invoke(moderation_messages)
    if mod_result.content == "True":
        st.warning("This is personal data and cannot be processed.")
    else:
        # Proceed with translation
        ai_msg = llm.invoke(translation_messages)
        with st.chat_message("assistant"):
            st.write(ai_msg.content)