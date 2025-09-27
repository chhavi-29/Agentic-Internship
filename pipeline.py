import fitz  # PyMuPDF
import os
import zipfile
from PyPDF2 import PdfWriter, PdfReader

# Keywords to detect opinion/editorial sections
KEYWORDS = ["opinion", "editorial"]

def extract_zip(zip_path, extract_to="extracted_pdfs"):
    """Extract the zip file containing PDFs"""
    print(f"📂 Extracting {zip_path}...")
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_to)
    print(f"✅ Extracted to {extract_to}")
    return extract_to

def find_opinion_pages(pdf_path):
    """Find pages containing opinion/editorial keywords"""
    print(f"🔎 Processing {pdf_path}")
    doc = fitz.open(pdf_path)
    opinion_pages = []
    for i, page in enumerate(doc):
        text = page.get_text().lower()
        if any(keyword in text for keyword in KEYWORDS):
            print(f"   👉 Found keyword on page {i+1}")
            opinion_pages.append(i)
    doc.close()
    return opinion_pages

def main():
    zip_path = "newspapers.zip"   # expecting zip in same folder as script
    extract_dir = extract_zip(zip_path)

    writer = PdfWriter()
    total_pages = 0

    for root, _, files in os.walk(extract_dir):
        for file in files:
            if file.endswith(".pdf"):
                pdf_path = os.path.join(root, file)
                pages = find_opinion_pages(pdf_path)

                if pages:
                    print(f"   ✅ Extracting {len(pages)} pages from {file}")
                    reader = PdfReader(pdf_path)
                    for p in pages:
                        writer.add_page(reader.pages[p])  # add page directly
                        total_pages += 1
                else:
                    print(f"   ❌ No opinion/editorial pages found in {file}")

    if total_pages > 0:
        output_file = "merged_opinions.pdf"
        with open(output_file, "wb") as f:
            writer.write(f)
        print(f"\n🎉 Done! Merged {total_pages} pages into: {output_file}")
    else:
        print("\n⚠️ No opinion/editorial pages found in any PDF.")

if __name__ == "__main__":
    main()
