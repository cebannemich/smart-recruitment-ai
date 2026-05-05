from openpyxl import Workbook
import os

EXCEL_DIR = "export"
EXCEL_FILE = "candidates.xlsx"


def export_to_excel(data: dict):

    os.makedirs(EXCEL_DIR, exist_ok=True)

    file_path = os.path.join(EXCEL_DIR, EXCEL_FILE)

    wb = Workbook()
    ws = wb.active

    ws.append(["Nom", "Prenom", "Email", "Telephone", "Pays", "Skills"])

    ws.append([
        data.get("nom"),
        data.get("prenom"),
        data.get("email"),
        data.get("telephone"),
        data.get("pays"),
        ", ".join(data.get("skills", []))
    ])

    wb.save(file_path)

    return file_path