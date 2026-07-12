import fitz

def extract_text(pdf_path):
    """
    Reads a PDF file and returns all text.
    """

    document = fitz.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text