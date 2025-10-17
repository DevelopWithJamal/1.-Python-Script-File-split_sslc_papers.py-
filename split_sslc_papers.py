import pypdf
import os
from pathlib import Path

# --- CONFIGURATION ---

# 1. Input File: Rename your large PDF to match this, or change this variable.
INPUT_PDF_NAME = "SSLC_Exam_Paper_Full.pdf" 

# 2. Output Mapping: Define the file names and page ranges (1-based, inclusive).
# ⚠️ ⚠️ ⚠️ USER MUST UPDATE THESE PAGE RANGES FOR THEIR SPECIFIC PDF ⚠️ ⚠️ ⚠️
# The page numbers below are placeholders!
SUBJECT_PAGES = {
    # Format: "File_Name_Prefix": (StartPage_1Based, EndPage_1Based)
    "01_Tamil_First_Lang": (1, 10),           
    "02_English_Second_Lang": (11, 20),        
    "03_Mathematics_Core": (21, 35),    
    "04_Science_Core": (36, 50),        
    "05_SocialScience_Core": (51, 65),  
    # Add more subjects here if needed, following your PDF's structure
}
# --- END CONFIGURATION ---

# --- Core Splitting Logic ---

def split_pdf_by_subjects(input_file, subject_map):
    """Opens a PDF and splits it into multiple files based on defined page ranges."""
    
    if not Path(input_file).exists():
        print(f"ERROR: Input file '{input_file}' not found. Please ensure it's in this directory.")
        return

    try:
        reader = pypdf.PdfReader(input_file)
        
        print(f"Processing '{input_file}' with {len(reader.pages)} pages.")
        print("-" * 50)
        print("Starting batch split based on user-defined page ranges...")

        for filename_prefix, page_range in subject_map.items():
            start_page_1based, end_page_1based = page_range
            
            # Convert 1-based index to Python's 0-based index for slicing
            start_index = start_page_1based - 1
            end_index_exclusive = end_page_1based

            # Basic Validation checks
            if start_index >= end_index_exclusive or start_index < 0:
                print(f"SKIPPED: {filename_prefix} - Invalid range ({start_page_1based}-{end_page_1based}).")
                continue
            
            if end_index_exclusive > len(reader.pages):
                # Adjust if the range exceeds the actual PDF page count
                print(f"Warning: Range for {filename_prefix} adjusted to {start_page_1based}-{len(reader.pages)} (Actual End).")
                end_index_exclusive = len(reader.pages)

            # Create a new writer and extract the pages using slicing
            writer = pypdf.PdfWriter()
            pages_to_extract = reader.pages[start_index:end_index_exclusive] 
            
            for page in pages_to_extract:
                writer.add_page(page)

            output_file = f"{filename_prefix}.pdf"
            
            if len(writer.pages) > 0:
                with open(output_file, "wb") as output_stream:
                    writer.write(output_stream)
                print(f"SUCCESS: Saved {output_file} (Pages {start_page_1based}-{end_page_1based})")
            else:
                print(f"SKIPPED: {filename_prefix} - Range resulted in 0 pages.")

        print("-" * 50)
        print("Splitting complete! New PDFs are ready. Remember to verify the content.")

    except Exception as e:
        print(f"\nFATAL ERROR: An unexpected error occurred during processing: {e}")

if __name__ == "__main__":
    split_pdf_by_subjects(INPUT_PDF_NAME, SUBJECT_PAGES)
