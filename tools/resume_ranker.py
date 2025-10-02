from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_community.document_loaders import PyPDFLoader
import streamlit as st, os

def rank_resume(job_description, resume_text):
    """ Compare Resume with Job Description and rank it. Show plus and minus points. """
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash-lite", temperature=0.3)

    template = """
    You are an expert HR resume reviewer.

    Task: Evaluate the candidate's Resume against the given Job Description.

    Provide:
    - Overall Resume Match Score (out of 100)
    - Plus Points (✅ strengths where the resume matches JD well)
    - Minus Points (❌ missing or weak areas compared to JD)

    --- Job Description: {job_description}
    --- Candidate Resume: {resume_text}

    --- Output in this format:
    Score: XX/100

    ✅ Plus Points:
    - ...
    - ...

    ❌ Minus Points:
    - ...
    - ...
    """

    prompt = PromptTemplate(
        input_variables=["job_description", "resume_text"],
        template=template,
    )

    chain = LLMChain(llm=llm, prompt=prompt)
    response = chain.invoke({"job_description": job_description, "resume_text": resume_text})
    return response['text']
