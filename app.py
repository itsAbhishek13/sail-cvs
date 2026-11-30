import csv
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

master_file_path = ""
changes_file_path = ""
changes_list = []
new_joiners = []

new_joiners_columns = [
    "SAIL_PERNO", "DOJ", "DOB", "PAN", "IFSC", "PERSONAL_EMAIL", "EMPLOYEE_KEY"
]

changes_columns = ["SAIL_PERNO", "Field", "Old", "New"]

def read_csv(path, key_field):
    data = {}
    with open(path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row.pop("YYYYMM", None)
            row.pop("UNIT_CD", None)
            row = {k: (v.strip() if v.strip() else "NA") for k, v in row.items()}
            data[row[key_field]] = row
    return data

def compare_files():
    global changes_list, new_joiners
    if not master_file_path or not changes_file_path:
        messagebox.showwarning("Missing File", "Please upload both files before comparing.")
        return

    key = "SAIL_PERNO"
    master_data = read_csv(master_file_path, key)
    changes_data = read_csv(changes_file_path, key)

    changes_list = []
    new_joiners = []

    for sail_id, new_row in changes_data.items():
        if sail_id in master_data:
            old_row = master_data[sail_id]
            for field in old_row:
                if field != key and field in new_row and old_row[field] != new_row[field]:
                    changes_list.append((sail_id, field, old_row[field], new_row[field]))
        else:
            new_joiners.append(new_row)

    messagebox.showinfo("Comparison Complete", "Files have been compared successfully.")

def upload_master():
    global master_file_path
    path = filedialog.askopenfilename(title="Select Master CSV File", filetypes=[["CSV files", "*.csv"]])
    if path:
        master_file_path = path
        master_label.config(text=f"Master File: {path.split('/')[-1]}")

def upload_changes():
    global changes_file_path
    path = filedialog.askopenfilename(title="Select Changes CSV File", filetypes=[["CSV files", "*.csv"]])
    if path:
        changes_file_path = path
        changes_label.config(text=f"Changes File: {path.split('/')[-1]}")

def search_tree(tree, search_text):
    for row in tree.get_children():
        tree.delete(row)

    if tree["columns"] == tuple(changes_columns):
        data = changes_list
        for item in data:
            if search_text.lower() in str(item).lower():
                tree.insert("", "end", values=item)
    else:
        data = new_joiners
        for row in data:
            filtered_row = [row.get(col, "NA") for col in new_joiners_columns]
            if search_text.lower() in str(filtered_row).lower():
                tree.insert("", "end", values=filtered_row)

def export_to_pdf(tree, cols, filename="Report.pdf", title_text="Report"):
    try:
        pdf = SimpleDocTemplate(filename, pagesize=landscape(A4))
        elements = []

        styles = getSampleStyleSheet()
        title = Paragraph(title_text, styles['Title'])
        elements.append(title)
        elements.append(Spacer(1, 12))

        data = [cols]
        for row_id in tree.get_children():
            row = tree.item(row_id)["values"]
            data.append(row)

        table = Table(data, repeatRows=1)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#AED6F1')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))

        for i in range(1, len(data)):
            bg_color = colors.whitesmoke if i % 2 == 0 else colors.lightgrey
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, i), (-1, i), bg_color)
            ]))

        elements.append(table)
        pdf.build(elements)
        messagebox.showinfo("PDF Exported", f"PDF has been saved as {filename}")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to export PDF: {e}")

def display_new_joiners():
    clear_result_frame()
    tk.Label(result_frame, text="New Joinees", font=("Arial", 12, "bold"), bg="#D0F0C0").pack(fill='x')
    if not new_joiners:
        tk.Label(result_frame, text="No new joinees").pack()
        return

    cols = new_joiners_columns
    tree = ttk.Treeview(result_frame, columns=cols, show="headings")
    for col in cols:
        tree.heading(col, text=col)
    tree.pack(pady=5, fill="both", expand=True)

    for row in new_joiners:
        filtered_row = [row.get(col, "NA") for col in cols]
        tree.insert("", "end", values=filtered_row)

    search_frame = tk.Frame(result_frame)
    search_frame.pack(pady=10)
    tk.Label(search_frame, text="Search:").pack(side="left")
    search_var = tk.StringVar()
    tk.Entry(search_frame, textvariable=search_var, width=50).pack(side="left", padx=10)
    tk.Button(search_frame, text="Search", bg="#5DADE2", fg="white", command=lambda: search_tree(tree, search_var.get())).pack(side="left")
    tk.Button(search_frame, text="Export to PDF", bg="#52BE80", fg="white", command=lambda: export_to_pdf(tree, cols, filename="New_Joiners_Report.pdf", title_text="New Joiners Report")).pack(side="left", padx=10)

def display_changes():
    clear_result_frame()
    tk.Label(result_frame, text="Changes Detected", font=("Arial", 12, "bold"), bg="#FADBD8").pack(fill='x')
    if not changes_list:
        tk.Label(result_frame, text="No changes found").pack()
        return

    cols = changes_columns
    tree = ttk.Treeview(result_frame, columns=cols, show="headings")
    for col in cols:
        tree.heading(col, text=col)
    tree.pack(pady=5, fill="both", expand=True)

    for row in changes_list:
        tree.insert("", "end", values=row)

    search_frame = tk.Frame(result_frame)
    search_frame.pack(pady=10)
    tk.Label(search_frame, text="Search:").pack(side="left")
    search_var = tk.StringVar()
    tk.Entry(search_frame, textvariable=search_var, width=50).pack(side="left", padx=10)
    tk.Button(search_frame, text="Search", bg="#5DADE2", fg="white", command=lambda: search_tree(tree, search_var.get())).pack(side="left")
    tk.Button(search_frame, text="Export to PDF", bg="#52BE80", fg="white", command=lambda: export_to_pdf(tree, cols, filename="Changes_Report.pdf", title_text="Changes Report")).pack(side="left", padx=10)

def clear_result_frame():
    for widget in result_frame.winfo_children():
        widget.destroy()

root = tk.Tk()
root.title("CSV Comparator GUI - SAIL")
root.geometry("1200x700")
root.configure(bg="white")

upload_frame = tk.Frame(root, bg="white")
upload_frame.pack(pady=10)

tk.Button(upload_frame, text="Upload Master File", command=upload_master, width=20, bg="#85C1E9").grid(row=0, column=0, padx=10)
tk.Button(upload_frame, text="Upload Changes File", command=upload_changes, width=20, bg="#85C1E9").grid(row=0, column=1, padx=10)
tk.Button(upload_frame, text="Compare Files", command=compare_files, width=20, bg="#58D68D").grid(row=0, column=2, padx=10)

master_label = tk.Label(upload_frame, text="Master File: Not selected", fg="green", bg="white")
master_label.grid(row=1, column=0, columnspan=2, sticky="w", pady=5)
changes_label = tk.Label(upload_frame, text="Changes File: Not selected", fg="green", bg="white")
changes_label.grid(row=2, column=0, columnspan=2, sticky="w", pady=5)

view_frame = tk.Frame(root, bg="white")
view_frame.pack(pady=10)
tk.Button(view_frame, text="View New Joinees", command=display_new_joiners, width=20, bg="#F7DC6F").grid(row=0, column=0, padx=10)
tk.Button(view_frame, text="View Changes", command=display_changes, width=20, bg="#FAD7A0").grid(row=0, column=1, padx=10)

result_frame = tk.Frame(root, bg="white")
result_frame.pack(fill="both", expand=True, padx=20, pady=10)

root.mainloop()
