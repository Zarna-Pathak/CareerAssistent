from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_community.document_loaders import PyPDFLoader
import streamlit as st, os

def generate_refined_resume(job_description, cv_file):
    """ Refines the resume based on job description using LLM. """
    cv_text = ""
    file_type = cv_file.name.split('.')[-1]

    if file_type == "pdf":
        try:
            temp_file_path = "temp_resume.pdf"
            with open(temp_file_path, "wb") as f:
                f.write(cv_file.getbuffer())
            loader = PyPDFLoader(temp_file_path)
            pages = loader.load_and_split()
            cv_text = "\n".join([page.page_content for page in pages])
            os.remove(temp_file_path)
        except Exception as e:
            st.error(f"Error reading PDF file: {e}")
            return None
    elif file_type == "txt":
        try:
            cv_text = cv_file.getvalue().decode("utf-8")
        except Exception as e:
            st.error(f"Error reading TXT file: {e}")
            return None
    else:
        st.error("Unsupported file type. Please upload a PDF or TXT file.")
        return None

    if not cv_text:
        st.error("Could not extract text from the provided Resume.")
        return None

    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash-lite", temperature=0.4)

    template = """
    You are a professional career consultant.
    Refine the candidate's resume based on the Job Description provided.

    - Emphasize relevant skills and achievements.
    - Add missing keywords from the JD (if applicable).
    - Rephrase bullet points to align with industry standards.
    - Remove unrelated or less relevant details.
    - Maintain a professional and ATS-friendly format.

    --- Job Description: {job_description}
    --- Original Resume: {cv_text}

    --- Refined Resume:
    """

    prompt = PromptTemplate(
        input_variables=["job_description", "cv_text"],
        template=template,
    )

    chain = LLMChain(llm=llm, prompt=prompt)
    response = chain.invoke({"job_description": job_description, "cv_text": cv_text})
    return response['text']
