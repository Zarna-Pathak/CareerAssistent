from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_community.document_loaders import PyPDFLoader
import streamlit as st, os

def generate_cover_letter(job_description, cv_file):
    # Parse file (PDF or TXT)
    cv_text = ""
    file_type = cv_file.name.split('.')[-1]

    if file_type == "pdf":
        temp_file_path = "temp_cv.pdf"
        with open(temp_file_path, "wb") as f:
            f.write(cv_file.getbuffer())
        loader = PyPDFLoader(temp_file_path)
        pages = loader.load_and_split()
        cv_text = "\n".join([p.page_content for p in pages])
        os.remove(temp_file_path)
    else:
        cv_text = cv_file.getvalue().decode("utf-8")

    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash-lite", temperature=0.3)

    template = """
    You are an expert career consultant. Your task is to write a compelling cover letter.
    The user will provide you with a Job Description and the content of their Resume (CV).

    Your cover letter should:
    - Be professional, concise, and enthusiastic.
    - Directly reference the candidate's skills and experiences from the CV that are most relevant to the job description.
    - Explain how the candidate is a strong fit for the role.
    - Start with a proper salutation (e.g., "Dear Hiring Manager,").
    - End with a professional closing,
    - Also give the email and social media links if provided in resume.

    --- Job Description: {job_description}
    --- Candidate's Resume: {cv_text}

    --- Generated Cover Letter:
    """

    prompt = PromptTemplate(
        input_variables=["job_description", "cv_text"], template=template
    )

    chain = LLMChain(llm=llm, prompt=prompt)
    response = chain.invoke({"job_description": job_description, "cv_text": cv_text})
    return response["text"]
