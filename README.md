# 🧹 CSV Cleaner

A free Python tool that cleans messy CSV files in seconds: trims extra spaces, removes duplicate and empty rows, normalizes messy headers, and prints a clear summary report.

## Who it helps
Anyone working with customer lists, product sheets, leads, or exports from Excel/WhatsApp/forms — virtual assistants, shop owners, and freelancers who waste time cleaning spreadsheets by hand.

## How to use
Python 3, no installation needed (standard library only):

```bash
# Basic clean -> creates sample_messy_cleaned.csv
python3 csv_cleaner.py sample_messy.csv

# Choose output name + drop completely-empty columns too
python3 csv_cleaner.py customers.csv -o clean.csv --drop-empty-cols

# Keep original header names
python3 csv_cleaner.py customers.csv --keep-headers
```

Try it on the included `sample_messy.csv` to see duplicates, blank rows, and messy headers get fixed.

## Features
- Trims whitespace in every cell and header
- Removes duplicate rows and empty rows
- Optional: drops completely-empty columns
- Normalizes headers (` Customer Name ` -> `customer_name`), de-duplicates repeated headers
- Summary report: rows in, duplicates/empty removed, rows out

## Tests
```bash
python3 -m unittest test_csv_cleaner -v
```

---

## 🤝 Work With Me

Free tool by **Muhammad Ahtisham Irfan** — Front-End Developer & Virtual Assistant helping small businesses and agencies with clean, fast websites and reliable remote support.

- 💬 WhatsApp: https://wa.me/923079783046
- 💼 LinkedIn: https://www.linkedin.com/in/ahtisham-irfan/
- 📧 Email: ahtishamsoftwaredeveloper@gmail.com

MIT License — free to use, share, and modify.
