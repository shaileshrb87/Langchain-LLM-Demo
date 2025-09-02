import os
from dotenv import load_dotenv
load_dotenv()

from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")

# prompt template 

prompt =ChatPromptTemplate.from_messages(
    [
        ("system","You are helpful assistant , Respond the Question Asked"),
        ("user","Question:{question}")
    ]
)

st.title("Langchain Demo with LLMs")
input_text=st.text_input("Ask Something")

# ollama model
llm = Ollama(model="llama3.2:latest")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))
    