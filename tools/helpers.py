import io
from docx import Document

def create_docx(resume_text):
    doc = Document()
    for line in resume_text.splitlines():
        line = line.strip()
        if not line:
            continue
        elif line.lower().startswith(("summary", "skills", "experience", "projects", "education")):
            doc.add_heading(line.replace("**", ""), level=1)
        elif line.startswith("-") or line.startswith("•"):
            doc.add_paragraph(line.lstrip("-• "), style="List Bullet")
        else:
            doc.add_paragraph(line)
    bio = io.BytesIO()
    doc.save(bio)
    bio.seek(0)
    return bio
