from document_parser import extract_text_from_pdf

pdf_path = "uploads/Dastagiri_Goud_VAPT_Resume.pdf"

text = extract_text_from_pdf(pdf_path)

print(text[:1000])

with open(
    "data/document.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write(text)

print("Text saved successfully")