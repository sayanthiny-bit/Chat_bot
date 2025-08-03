from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st

st.title("Sayanthiny's Show Chat Bot") 
input_txt = st.text_input("Please enter your Queries here...")


prompt = ChatPromptTemplate.from_messages(
    [("system", "You are a helpful AI assistence. your name is Sayanthiny's Assistence"), 
     ("user", "user query: {query}")]
) 

llm = Ollama(model = "gemma3:4b")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser

if input_txt: 
    st.write(chain.invoke({"query":input_txt}))