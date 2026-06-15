"""
pdf_reader.py — Utility for reading text from PDF and TXT files.

Supports extracting text from uploaded PDF and plain-text files
so the AI can summarize or analyze them.
"""

import PyPDF2
import io


def read_pdf(uploaded_file) -> str:
    """
    Extract text from a PDF file uploaded via Streamlit's file_uploader.

    Parameters
    ----------
    uploaded_file : UploadedFile
        A file object from st.file_uploader (type="pdf").

    Returns
    -------
    str
        The extracted text from all pages, joined by newlines.
    """
    text_parts: list[str] = []

    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))

        for page_num, page in enumerate(pdf_reader.pages, start=1):
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)

    except Exception as e:
        return f"Error reading PDF: {e}"

    if not text_parts:
        return "Could not extract any text from the PDF. The file may be scanned or image-based."

    return "\n".join(text_parts)


def read_txt(uploaded_file) -> str:
    """
    Read text from a plain .txt file uploaded via Streamlit's file_uploader.

    Parameters
    ----------
    uploaded_file : UploadedFile
        A file object from st.file_uploader (type="txt").

    Returns
    -------
    str
        The decoded text content of the file.
    """
    try:
        return uploaded_file.read().decode("utf-8")
    except UnicodeDecodeError:
        try:
            uploaded_file.seek(0)
            return uploaded_file.read().decode("latin-1")
        except Exception as e:
            return f"Error reading text file: {e}"


def extract_text(uploaded_file) -> str:
    """
    Detect file type and extract text accordingly.

    Parameters
    ----------
    uploaded_file : UploadedFile
        A file object from st.file_uploader.

    Returns
    -------
    str
        The extracted text content.
    """
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return read_pdf(uploaded_file)
    elif filename.endswith(".txt"):
        return read_txt(uploaded_file)
    else:
        return "Unsupported file type. Please upload a PDF or TXT file."
