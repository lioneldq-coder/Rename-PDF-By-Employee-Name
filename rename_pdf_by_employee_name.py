#!/usr/bin/env python3
"""
Rename PDF files in a folder based on employee names found inside each PDF page.
"""

import os
import re
import pdfplumber
from PyPDF2 import PdfWriter, PdfReader

# List of employees (exact spelling as you want in filenames)
employee_names = [
    "Alessandro Giuntini",
    "Hendri Mosterd Van Niekerk",
    "Estelle Barrosão Lopes",
    "Viegas Lopes",
    "Filipe Rocha Guerra da Silva",
    "Jair Nunes Neves",
    "Fernando Miguel Marques Félix de Azevedo",
    "Sophie Audrey Noirjean Soares Mendes",
    "Mathieu Pierre Kevin Maurin",
    "Cyril Raphaël Louis Lener",
    "Kelly Kempa",
    "Nuno Filipe Santos Rodrigues",
    "Antoinette Philippe N. Dachsbeck",
    "Pedro Miguel Martins Caldeira"
]

# Folder containing the split PDFs
input_folder = input("Enter the folder with split PDFs: ").strip()

# Output folder for renamed PDFs
output_folder = input("Enter the folder to save renamed PDFs: ").strip()
os.makedirs(output_folder, exist_ok=True)


# --------------- SCRIPT ----------------

for filename in os.listdir(input_folder):
    if not filename.lower().endswith(".pdf"):
        continue

    file_path = os.path.join(input_folder, filename)

    # Open the PDF and keep it open
    with open(file_path, "rb") as f:
        reader = PdfReader(f)
        page = reader.pages[0]  # single-page PDF

        # Extract text using pdfplumber
        page_text = ""
        try:
            with pdfplumber.open(file_path) as pdf:
                page_text = pdf.pages[0].extract_text()
        except:
            pass

        # Default filename
        new_name = filename.replace(".pdf", "")

        # Match employee name
        for name in employee_names:
            if page_text and name in page_text:
                new_name = name
                break

        # Clean filename
        new_name = re.sub(r'[\/:*?"<>|]', '_', new_name)
        new_file_path = os.path.join(output_folder, f"{new_name}.pdf")

        # Save the page while the file is still open
        writer = PdfWriter()
        writer.add_page(page)
        with open(new_file_path, "wb") as out_f:
            writer.write(out_f)

        print(f"✅ Saved {new_file_path}")


print("\nAll PDFs have been renamed!")
