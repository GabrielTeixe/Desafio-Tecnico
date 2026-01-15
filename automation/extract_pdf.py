import pdfplumber
import re

pdf_path ="data/raw/pdfs/Stock Report for 2016-07.pdf"

records = []

with pdfplumber.open(pdf_path) as pdf:
    page = pdf.pages[0]
    text = page.extract_text()

lines = text.split("\n")

#Pega o mês de referência no formato YYYY-MM do título do PDF

header = lines[0]
match = re.search(r"Stock Report for (\d{4}-\d{2})", header)
reference_month = match.group(1)

#Ignora o cabeçalho da tabela
data_lines = lines[2:]

for line in data_lines:
    parts = line.split()

    unit_price = float(parts[-1])
    units_in_stock = int(parts[-2])
    units_sold = int(parts[-3])

    category = parts[0]
    product_name = "" .join(parts[1:-3])

    records.append ({
        "reference_month": reference_month,
        "category": category,
        "product_name": product_name,
        "units_sold": units_sold,
        "units_in_stock": units_in_stock,
        "unit_price": unit_price
    })

for r in records[:3]:
    print(r)

import pandas as pd

df = pd.DataFrame(records)

df = df.dropna()
df = df[df["units_sold"] >=0]
df = df[df["units_in_stock"] >=0]
df = df[df["unit_price"] >=0]

print(df.head())

