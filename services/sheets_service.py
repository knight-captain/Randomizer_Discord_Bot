# services/sheets_service.py
import os
import random

# Toggle between modes: "public" or "service"
MODE = os.getenv("SHEETS_MODE", "public")  # default to public

_items_cache = []

def load_items():
    global _items_cache

    if MODE == "public":
        import pandas as pd
        # Expect env vars: SHEET_ID and SHEET_NAME
        sheet_id = os.getenv("SHEET_ID")
        sheet_name = os.getenv("SHEET_NAME", "Sheet1")

        url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={sheet_name}"
        df = pd.read_csv(url)
        _items_cache = df.to_dict(orient="records")

    elif MODE == "service":
        import gspread
        from oauth2client.service_account import ServiceAccountCredentials

        scope = ["https://spreadsheets.google.com/feeds",
                 "https://www.googleapis.com/auth/drive"]

        creds = ServiceAccountCredentials.from_json_keyfile_name(
            "data/credentials.json", scope
        )
        client = gspread.authorize(creds)

        # Expect env var: SHEET_NAME
        sheet_name = os.getenv("SHEET_NAME", "Sheet1")
        sheet = client.open(os.getenv("SHEET_TITLE")).worksheet(sheet_name)

        _items_cache = sheet.get_all_records()

    else:
        raise ValueError("Invalid SHEETS_MODE. Use 'public' or 'service'.")

    return _items_cache


def get_items(category=None):
    if not _items_cache:
        load_items()

    if category:
        return [i for i in _items_cache if str(i.get("Category", "")).lower() == category.lower()]
    return _items_cache


def draw_items(items, count=1, duplicates=False):
    if not items:
        return []

    if count == 0:
        return items

    if duplicates:
        return [random.choice(items) for _ in range(count)]
    else:
        return random.sample(items, min(count, len(items)))