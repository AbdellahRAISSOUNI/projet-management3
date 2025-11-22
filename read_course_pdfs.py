
import PyPDF2
import os

pdf_files = [
    "cours/MANAGEMENT 3 - CHAP1 & CHAP2.pdf",
    "cours/CHAP 3 - ETUDE COMMERCIALE & TECHNIQUE.pdf",
    "cours/CHAP 3 - ETUDE FINANCIERE.pdf",
    "cours/CHAP 4 - CREATION D'ENTREPRISE - CHOIX ET DEMARCHES.pdf",
    "cours/Annexe_Exemple Plan Affaires.pdf"
]

output_file = "course_context.txt"

def extract_text_from_pdfs():
    with open(output_file, "w", encoding="utf-8") as out_f:
        for pdf_path in pdf_files:
            if not os.path.exists(pdf_path):
                print(f"File not found: {pdf_path}")
                continue
            
            try:
                print(f"Processing {pdf_path}...")
                reader = PyPDF2.PdfReader(pdf_path)
                out_f.write(f"\n\n{'='*50}\nFILE: {os.path.basename(pdf_path)}\n{'='*50}\n\n")
                
                for i, page in enumerate(reader.pages):
                    text = page.extract_text()
                    out_f.write(f"\n--- Page {i+1} ---\n")
                    out_f.write(text)
                    out_f.write("\n")
                print(f"Finished {pdf_path}")
            except Exception as e:
                print(f"Error reading {pdf_path}: {e}")

if __name__ == "__main__":
    extract_text_from_pdfs()

