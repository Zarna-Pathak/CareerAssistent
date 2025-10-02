import streamlit as st
from core.graph_builder import build_graph
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    st.title("AI Career Assistant 🤖")
    user_query = st.text_input("What would you like help with?")
    jd = st.text_area("Paste Job Description:")
    resume_file = st.file_uploader("Upload your Resume (PDF or TXT)", type=["pdf", "txt"])

    if st.button("Submit"):
        if not resume_file or not jd:
            st.warning("Please upload both Resume and Job Description.")
            return

        graph_app = build_graph()
        inputs = {
            "user_query": user_query,
            "job_description": jd,
            "resume_file": resume_file,
            "result": None,
        }
        output = graph_app.invoke(inputs)
        st.subheader("Result:")
        st.write(output["result"])

if __name__ == "__main__":
    main()
