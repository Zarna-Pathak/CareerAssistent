from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv
import os

load_dotenv()  # Load GOOGLE_API_KEY

# Load a light-weight model
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash-lite", temperature=0)

# Define routing prompt
template = """
You are a routing assistant for a career support chatbot.

The user can ask for one of these 3 services:
1. **cover_letter_tool** → When user wants help writing or generating a cover letter.
2. **refine_resume_tool** → When user wants their resume improved, optimized, or tailored to a job.
3. **rank_resume_tool** → When user wants their resume evaluated or scored against a job description.

Decide which one best fits the user’s query.
Respond with ONLY one of these three tool names:
- cover_letter_tool
- refine_resume_tool
- rank_resume_tool

User Query: {query}
Tool:
"""

prompt = PromptTemplate(input_variables=["query"], template=template)
chain = LLMChain(llm=llm, prompt=prompt)

def llm_router(state):
    user_query = state["user_query"]
    response = chain.invoke({"query": user_query})
    tool_name = response["text"].strip()

    # Safety fallback
    valid_tools = ["cover_letter_tool", "refine_resume_tool", "rank_resume_tool"]
    if tool_name not in valid_tools:
        tool_name = "rank_resume_tool"  # fallback if unclear

    return {"next": tool_name}
