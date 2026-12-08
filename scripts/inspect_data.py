from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

# بررسی فایل CSV
csv_file = DATA_DIR / "Iran_population.csv"

df = pd.read_csv(csv_file)

print("\n========== Iran Population ==========")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())


# بررسی فایل‌های Excel
excel_files = sorted(DATA_DIR.glob("*.xlsx"))

for file in excel_files:
    print(f"\n========== {file.name} ==========")

    excel = pd.ExcelFile(file)

    print("Sheets:", excel.sheet_names)

    for sheet in excel.sheet_names:
        df = pd.read_excel(file, sheet_name=sheet)

        print(f"\n--- Sheet: {sheet} ---")
        print("Shape:", df.shape)
        print("Columns:", df.columns.tolist())
        print(df.head(3))
