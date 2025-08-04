PDF Protector
=============

This is a simple Python script to encrypt a PDF file with a password using the PyPDF2 library.
It reads an input PDF, encrypts it, and saves a password-protected version to a new file.

--------------------
REQUIREMENTS
--------------------

- Python 3.6 or higher
- PyPDF2 library

Install the dependency using:

    pip install PyPDF2

--------------------
USAGE
--------------------

Run the script from the command line:

    python pdf_protector.py <input_pdf_path> <output_pdf_path> <password>

Parameters:
- <input_pdf_path>: Path to the original PDF file.
- <output_pdf_path>: Path where the encrypted PDF will be saved.
- <password>: Password to secure the PDF.

Example:

    python pdf_protector.py Freel_It_Brand_Identity.pdf protected_output.pdf 123456

This encrypts 'Freel_It_Brand_Identity.pdf' with the password '123456' and creates 'protected_output.pdf'.

--------------------
FEATURES
--------------------

- Password-protect any PDF
- Simple command-line interface
- Error handling for missing files or unexpected issues

--------------------
NOTES
--------------------

- This script uses standard PDF encryption.
- It prevents unauthorized opening of the file.
- It does NOT prevent deletion, renaming, or editing of the file from the file system.
- It does NOT decrypt already encrypted PDFs.

--------------------
PROJECT STRUCTURE
--------------------

.
├── pdf_protector.py
└── README.txt

