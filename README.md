# Smart CSV Comparator System for Employee Data Validation

A Python + Tkinter desktop application that compares a **master** employee CSV against an **updated** CSV, using the unique key `SAIL_PERNO`. It finds field-level changes and newly added employees, lets you search the results, and exports them to PDF.

Developed as a vocational training project at **SAIL – Bokaro Steel Plant (BSL)** by Abhishek Kumar, B.Tech Electronics & Computer Science, KIIT University, Bhubaneswar.

## Features

- Upload a master CSV and a changes CSV through a simple GUI
- Detects **new joiners** (IDs present only in the changes file)
- Detects **field-wise changes** (e.g. email, IFSC, VPF amount, cost center) for existing employees
- Empty values are normalised to `NA`; `YYYYMM` and `UNIT_CD` columns are ignored in the comparison
- Search box to filter the displayed results
- Export either result table to a PDF report
- Pop-up messages for success and errors

## Screenshots

| Main window | Select master file |
|---|---|
| ![Main](docs/screenshots/01-main-interface.png) | ![Master](docs/screenshots/02-select-master-file.png) |

| Select changes file | Comparison complete |
|---|---|
| ![Changes](docs/screenshots/03-select-changes-file.png) | ![Done](docs/screenshots/04-comparison-complete.png) |

## Requirements

- Python 3.8+
- Tkinter (bundled with Python on Windows/macOS; on Debian/Ubuntu run `sudo apt install python3-tk`)
- [ReportLab](https://pypi.org/project/reportlab/) for the PDF export

```bash
pip install -r requirements.txt
```

## Usage

```bash
python app.py
```

1. Click **Upload Master File** and pick the original CSV.
2. Click **Upload Changes File** and pick the updated CSV.
3. Click **Compare Files**.
4. Click **View New Joinees** or **View Changes** to see the results.
5. Use **Search** to filter, and **Export to PDF** to save `New_Joiners_Report.pdf` or `Changes_Report.pdf` in the folder you ran the app from.

To try it without real data, use the synthetic files in [`sample_data/`](sample_data/).

## CSV format

Both files need a header row and a `SAIL_PERNO` column. Columns shown for new joiners:
`SAIL_PERNO, DOJ, DOB, PAN, IFSC, PERSONAL_EMAIL, EMPLOYEE_KEY`.
Any other column present in both files is compared field by field.

## Project structure

```
.
├── app.py                 # the full application
├── requirements.txt
├── sample_data/           # synthetic demo CSVs (no real employee data)
├── docs/
│   ├── PROJECT_REPORT.md  # text of the project report
│   └── screenshots/
└── README.md
```

## Data privacy

This tool is built for HR data (PAN, bank details, dates of birth). **Do not commit real employee files or generated reports.** The `.gitignore` blocks all `.csv` files except those in `sample_data/`, and the generated PDFs. All sample data here is fictional.

## Future work

- Login authentication
- Email alerts for new joiners
- Database connectivity (SQLite / MySQL)
- Standalone Windows executable
- Excel (`.xlsx`) support
