import io
from fastapi import UploadFile


async def extract_text(file: UploadFile) -> str:
    """Extract plain text from an uploaded CV file (PDF, DOCX, or TXT)."""
    contents = await file.read()
    filename = (file.filename or "").lower()

    if filename.endswith(".txt"):
        return contents.decode("utf-8", errors="replace")

    if filename.endswith(".docx"):
        return _extract_docx(contents)

    if filename.endswith(".pdf"):
        return _extract_pdf(contents)

    # Fallback: try plain text
    try:
        return contents.decode("utf-8", errors="replace")
    except Exception:
        raise ValueError(f"Unsupported file type: {file.filename}")


def _extract_docx(data: bytes) -> str:
    try:
        from docx import Document
        doc = Document(io.BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    except ImportError:
        raise RuntimeError("python-docx not installed. Run: pip install python-docx")


def _extract_pdf(data: bytes) -> str:
    try:
        import pdfplumber
        with pdfplumber.open(io.BytesIO(data)) as pdf:
            pages = [page.extract_text() or "" for page in pdf.pages]
        return "\n".join(pages)
    except ImportError:
        raise RuntimeError("pdfplumber not installed. Run: pip install pdfplumber")
