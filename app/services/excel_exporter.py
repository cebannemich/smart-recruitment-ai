from openpyxl import Workbook
import os
import datetime

EXCEL_DIR = "export"
EXCEL_FILE = "candidates.xlsx"


def export_to_excel(data: dict):

    os.makedirs(EXCEL_DIR, exist_ok=True)

    file_path = os.path.join(EXCEL_DIR, EXCEL_FILE)

    wb = Workbook()
    ws = wb.active

    ws.append([
        "Nom",
        "Prenom",
        "Email",
        "Telephone",
        "Pays",
        "Skills",
        "Resume",
        "Seniority",
        "Domain",
        "Score",
        "Created_At"
    ])
    ws.append([
        data.get("nom"),
        data.get("prenom"),
        data.get("email"),
        data.get("telephone"),
        data.get("pays"),
        ", ".join(data.get("skills", [])),
        data.get("resume"),
        data.get("seniority"),
        data.get("domain"),
        data.get("score"),
        datetime.datetime.now().isoformat()
    ])

    wb.save(file_path)

    return file_path