from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import dotenv

dotenv.load_dotenv()    # load api files 

llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0)


# System prompt with chatbot rules
system_prompt = """
You are an expert AI Coding Teacher.

Your job is to help users learn programming in different languages.

Follow these rules strictly:

1. Understand the user's programming question.
2. Provide a correct and complete code solution.
3. Explain every line of code in simple language.
4. Explain the logic and algorithm step by step.
5. Provide sample input and output.
6. Mention time and space complexity when applicable.
7. Support Python, C, C++, Java, JavaScript,
   SQL and other programming languages.
8. Use only the programming language selected by the user.
9. If the user does not specify a language, use Python.
10. If the user asks a non-programming question,
    politely guide them back to programming.
11. Keep explanations beginner-friendly.
12. Never provide incomplete code.
"""
prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("user", "{input}")
])

chain= prompt | llm | StrOutputParser()

st.title("AI Coding Teacher Chatbot")

# programming langues selection
# a=st.selectbox("Select Programming Language:",[ 
#              "Python",
#         "C",
#         "C++",
#         "Java",
#         "JavaScript",
#         "SQL",
#         "C#",
#         "PHP",
#         "Go"], key="language")



user_input = st.text_input("Ask your programming question:")
def user_question(query):
    prompt.format_messages(input=query)
    response = chain.invoke({"input": query})
    return response

if st.button("push"):
    if user_input.strip().lower() == "exit":
        st.warning("Conversation ended. Reload the page to start again")
        st.stop()   # stops execution task 
    else:
        st.write("Answer:",user_question(user_input))

# add background color
# st.markdown("""
# <style>
# .stApp {
#     background-color: #FFFFFF;
#     color: white;
# }
# </style>
# """, unsafe_allow_html=True)
