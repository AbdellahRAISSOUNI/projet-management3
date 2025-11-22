
import PyPDF2
import os

pdf_path = "DesignLab_3D (1).pdf"
output_text_file = "pdf_content.txt"
images_dir = "extracted_images"

def extract_text_and_images(path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    if not os.path.exists(images_dir):
        os.makedirs(images_dir)

    try:
        reader = PyPDF2.PdfReader(path)
        print(f"Number of pages: {len(reader.pages)}")
        
        # Extract Text
        with open(output_text_file, "w", encoding="utf-8") as f:
            f.write(f"Number of pages: {len(reader.pages)}\n\n")
            for i, page in enumerate(reader.pages):
                text = page.extract_text()
                f.write(f"\n--- Page {i+1} ---\n")
                f.write(text)
                f.write("\n")
        print(f"Text extracted to {output_text_file}")

        # Extract Images
        print("\nExtracting images...")
        image_count = 0
        for i, page in enumerate(reader.pages):
            if '/XObject' in page['/Resources']:
                xObject = page['/Resources']['/XObject'].get_object()
                for obj in xObject:
                    if xObject[obj]['/Subtype'] == '/Image':
                        try:
                            size = (xObject[obj]['/Width'], xObject[obj]['/Height'])
                            data = xObject[obj].get_data()
                            
                            # Determine extension
                            ext = ""
                            if xObject[obj]['/Filter'] == '/DCTDecode':
                                ext = ".jpg"
                            elif xObject[obj]['/Filter'] == '/JPXDecode':
                                ext = ".jp2"
                            elif xObject[obj]['/Filter'] == '/FlateDecode':
                                ext = ".png"
                            elif xObject[obj]['/Filter'] == '/LZWDecode':
                                ext = ".tif"
                            
                            if ext:
                                image_filename = f"{images_dir}/page_{i+1}_img_{obj[1:]}{ext}"
                                with open(image_filename, "wb") as img_file:
                                    img_file.write(data)
                                image_count += 1
                        except Exception as img_err:
                            print(f"Failed to extract image on page {i+1}: {img_err}")
        
        print(f"Total images extracted: {image_count}")

    except Exception as e:
        print(f"Error reading PDF: {e}")

if __name__ == "__main__":
    extract_text_and_images(pdf_path)
