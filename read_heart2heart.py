
import PyPDF2
import os

pdf_path = "Rapport_Heart2Heart.pdf"
output_file = "heart2heart_content.txt"

def extract_text_from_pdf():
    if not os.path.exists(pdf_path):
        print(f"File not found: {pdf_path}")
        return

    try:
        print(f"Processing {pdf_path}...")
        reader = PyPDF2.PdfReader(pdf_path)
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"Number of pages: {len(reader.pages)}\n\n")
            # Read first 20 pages to get style/tone
            for i in range(min(20, len(reader.pages))):
                page = reader.pages[i]
                text = page.extract_text()
                f.write(f"\n--- Page {i+1} ---\n")
                f.write(text)
                f.write("\n")
                
            # Read a middle section (financial/technical) to see depth
            start_mid = len(reader.pages) // 2
            for i in range(start_mid, min(start_mid + 10, len(reader.pages))):
                 page = reader.pages[i]
                 text = page.extract_text()
                 f.write(f"\n--- Page {i+1} ---\n")
                 f.write(text)
                 f.write("\n")

        print(f"Text extracted to {output_file}")

    except Exception as e:
        print(f"Error reading PDF: {e}")

if __name__ == "__main__":
    extract_text_from_pdf()

