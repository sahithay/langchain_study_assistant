import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

st.title("📘 AI Study Assistant (LangChain Modern)")

topic = st.text_input("What do you want to learn?")

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.5
)

# Outline prompt
outline_prompt = PromptTemplate.from_template(
    """
    You are a teacher.

    Create a clear study outline for:
    {topic}
    """
)

# Explanation prompt
explain_prompt = PromptTemplate.from_template(
    """
    Explain the following outline in simple terms:

    {outline}
    """
)

# Quiz prompt
quiz_prompt = PromptTemplate.from_template(
    """
    Create 5 quiz questions based on the notes below:

    {notes}
    """
)

# Output parser
parser = StrOutputParser()

if st.button("Generate Study Material"):

    st.write("📌 Generating outline...")
    outline = (outline_prompt | llm | parser).invoke({"topic": topic})

    st.write("📘 Explaining topic...")
    notes = (explain_prompt | llm | parser).invoke({"outline": outline})

    st.write("📝 Creating quiz...")
    quiz = (quiz_prompt | llm | parser).invoke({"notes": notes})

    st.subheader("📌 Outline")
    st.write(outline)

    st.subheader("📘 Study Notes")
    st.write(notes)

    st.subheader("📝 Quiz Questions")
    st.write(quiz)