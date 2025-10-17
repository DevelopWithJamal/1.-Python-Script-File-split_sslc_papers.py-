# 📚 Exam Paper Splitter (SSLC/HSE PDF Utility)

This Python script (`split_sslc_papers.py`) automates the process of splitting a single, large PDF file (like a combined annual question paper set) into smaller, subject-specific PDF files based on user-defined page ranges.

It is designed for flexibility, allowing users to customize the exact subjects and page numbers according to the structure of their specific educational document.

## ⚙️ Prerequisites

1.  **Python:** Ensure you have Python 3.6 or newer installed on your system.
2.  **pypdf Library:** Install the necessary Python library via pip:
    ```bash
    pip install pypdf
    ```

## 🛠️ Setup and Customization (REQUIRED)

Before running the script, you **must** configure two variables inside the `split_sslc_papers.py` file:

### 1. Rename Your Input File

* Rename your source PDF document to match the variable in the script: **`SSLC_Exam_Paper_Full.pdf`**
* Place this renamed file in the **same folder** as the Python script.

### 2. Define Subject Pages

Open `split_sslc_papers.py` and customize the `SUBJECT_PAGES` dictionary.

* The format is: `"Output_File_Name_Prefix": (StartPage, EndPage)`
* **Pages are 1-based and inclusive.**

**Example of Customization:**

If your specific SSLC PDF has Tamil starting on page 1 and ending on page 10, you would set:

```python
SUBJECT_PAGES = {
    # --------------------------------------------------------------------------------------
    # Customize these ranges according to YOUR PDF's structure:
    "01_Tamil_First_Lang": (1, 10),       
    "02_English_Second_Lang": (11, 25),    # If English starts on page 11 and ends on page 25
    "03_Mathematics_Core": (26, 40),      # If Maths starts on page 26 and ends on page 40
    # ... and so on for all subjects ...
    # --------------------------------------------------------------------------------------
}
