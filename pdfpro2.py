import sys
import PyPDF2

def pdfpro2(input_path, output_path, password):
    try:
        reader = PyPDF2.PdfReader(input_path)
        writer = PyPDF2.PdfWriter()

        for page in reader.pages:
            writer.add_page(page)

        writer.encrypt(password)

        with open(output_path, 'wb') as f:
            writer.write(f)

        print(f"✅ PDF encrypted and saved as: {output_path}")

    except FileNotFoundError:
        print("❌ Error: Input PDF not found.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python pdf_protector.py <Freel_It_Brand_Identity.pdf> <protected_output.pdf> <123456>")
    else:
        input_pdf = sys.argv[1]
        output_pdf = sys.argv[2]
        password = sys.argv[3]
        pdfpro2(input_pdf, output_pdf, password)
