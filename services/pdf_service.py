import pdfplumber

def extract_text_from_pdf(pdf_path):

    text = ""

    try:

        with pdfplumber.open(pdf_path) as pdf:

            for page in pdf.pages:
                text += page.extract_text() + "\n"

        return text

    except Exception as e:

        print("PDF Extraction Error:", e)
        return ""