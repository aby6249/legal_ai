from docx import Document
import fitz


def extract_docx_text(file_path):

    doc = Document(file_path)

    full_text = []

    for para in doc.paragraphs:
        full_text.append(para.text)

    return "\n".join(full_text)



def extract_pdf_text(file_path):

    doc = fitz.open(file_path)

    text = ""

    for page in doc:
        text += page.get_text()

    return text



def extract_text(file_path):

    if file_path.endswith(".docx"):
        return extract_docx_text(file_path)

    elif file_path.endswith(".pdf"):
        return extract_pdf_text(file_path)

    else:
        return "Unsupported file type"