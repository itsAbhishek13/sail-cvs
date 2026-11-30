# Project Report: Smart CSV Comparator System for Employee Data Validation

SAIL Vocational Training Project, Bokaro Steel Plant (BSL)
Author: Abhishek Kumar, B.Tech Electronics & Computer Science, KIIT University, Bhubaneswar
Guided by: Mr. Chandan Kumar (AGM, C&IT, BSL)

## Abstract

In the age of digital data management, ensuring the accuracy of employee records is vital for organizational operations. The Smart CSV Comparator System for Employee Data Validation is a Python-based application developed to automate the comparison of employee data stored in CSV format. It compares a master dataset of employee records against an updated dataset, detecting discrepancies and identifying new entries using a unique key (`SAIL_PERNO`).

The system features a user-friendly graphical interface built using Tkinter, allows file uploads, supports intelligent data search, and displays the differences clearly. The system can export new employee records and differences into a structured PDF report.

Designed during an internship at SAIL (BSL), this solution bridges the gap between manual data verification and fully automated processing. It provides improved accuracy, faster results, and increased reliability, all essential for HR and administrative functions.

## Introduction

Modern organizations generate and manage extensive databases of employee records. These records frequently undergo updates, either due to internal changes or administrative adjustments. Managing these updates manually, especially across departments, is prone to human error, miscommunication, and significant time consumption. Organizations like SAIL (Bokaro Steel Plant) handle thousands of employee records, and the manual approach to data verification is not sustainable in the long run.

The Smart CSV Comparator System automates this process. This Python-Tkinter-based GUI application allows HR and administrative personnel to compare two CSV files, a master dataset and a new changes dataset. The software scans through these files, compares every entry using a unique employee ID (`SAIL_PERNO`), and outputs the changes found. The system flags modified data fields and identifies newly joined employees, enabling easy tracking and documentation.

Built-in search features improve usability, allowing data filtering based on PAN, IFSC, email, etc. The goal is to enhance data integrity, minimize manual labor, and improve operational efficiency.

## Objectives

- Build an automated tool for comparing employee datasets stored in CSV format.
- Identify newly added employees in the updated file who are not present in the master dataset.
- Highlight specific changes in employee data fields (e.g. PAN, Email, IFSC).
- Offer a clean, easy-to-navigate graphical interface using Tkinter.
- Facilitate data search and filtering based on common attributes.
- Export the comparison results to a structured PDF document.
- Deploy a reusable and lightweight solution useful for HR, Payroll, and Admin departments.
- Apply knowledge from vocational training at SAIL (BSL) to a real administrative problem.

## Existing System vs Proposed System

| Feature | Existing System | Proposed System (Smart CSV Comparator) |
|---|---|---|
| Mode of Operation | Manual and spreadsheet-based | Automated and GUI-based |
| Error Detection | Prone to human error | Accurate comparison using Python logic |
| Speed of Operation | Slow, time-consuming | Fast processing of large datasets |
| Search and Filtering | Manual filtering through Excel | Built-in search functionality |
| New Joiner Identification | Manual checking and cross-referencing | Automated detection with visual report |
| PDF Reporting | Manually generated | Automatically generated |
| Skill Requirement | Needs Excel proficiency | Minimal; simple GUI interface |
| Deployment Requirements | Excel + manual knowledge | Lightweight Python environment |

## System Architecture

A modular, layered design:

**User Interface Layer**: built with Tkinter; lets users select master and changes files; displays new joiners and modified records; offers search and export options.

**Processing Layer**: reads CSV files into dictionaries; compares entries by unique `SAIL_PERNO`; detects field changes and new additions.

**Output Layer**: displays results in structured tables; generates formatted PDFs; allows filtered searching and summary export.

## Implementation Details

- Language: Python
- Libraries: `csv`, `tkinter`, `tkinter.ttk`, `reportlab`
- File format supported: `.csv`
- Key functionality: file selection through the GUI, data cleaning (blank values become `NA`), dictionary-based record mapping by unique ID, search filters, visual display of differences and new joiners, PDF export for audit and HR processing

## GUI Explanation

The GUI has three main sections:

1. **File Upload Section**: buttons to upload the master and changes CSV files; selected file names are shown.
2. **Action Buttons**: *Compare Files* runs the comparison; *View New Joinees* and *View Changes* show the results.
3. **Result Display Area**: a TreeView table with a search box and an *Export to PDF* button.

Pop-up notifications confirm successful actions or report errors.

## Code Structure

- **Main GUI**: initializes the Tkinter window and widgets
- **File handling**: `read_csv()` reads and cleans CSV data
- **Comparator logic**: `compare_files()` compares row by row and field by field using `SAIL_PERNO`
- **Display and export**: `display_new_joiners()`, `display_changes()`, `search_tree()`, `export_to_pdf()`

The full source is in [`app.py`](../app.py).

## Testing and Validation

The system was tested with multiple datasets. Test cases included entries with no changes, new entries only, minor field differences (PAN, Email), and large files (>1000 records). PDF reports were cross-verified against manual comparisons.

## Conclusion

The Smart CSV Comparator System offers quick, reliable, and scalable validation of employee records. It addresses gaps in manual processing, reduces administrative effort, and promotes data integrity.

## Future Work

- Login authentication for access control
- Email alerts for new joiners
- Database connectivity (e.g. SQLite, MySQL)
- Standalone Windows application
- Excel (`.xlsx`) support

## Bibliography

- Python Official Documentation: https://docs.python.org/3/
- Tkinter GUI Programming by John Elder
- GeeksForGeeks Python CSV and Tkinter articles
- KIIT Lecture Notes
- SAIL BSL Internship Materials
