import pdfplumber
from .ocr import ocr_image

def extract_pdf_pages(pdf_path: str):
    pages = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                pages.append(text)
            else:
                image = page.to_image(resolution=300).original
                pages.append(ocr_image(image))

    return pages
