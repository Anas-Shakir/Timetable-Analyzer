import camelot
import pandas as pd



tables = camelot.read_pdf("pdfs/time-table.pdf", pages = "1", flavor = "stream", strip_text = "\n")

print(f"Tables found on page 1: {tables.n}")

if tables.n > 0:
    df = tables[0].df  # Make as data frame
    df.to_csv('output.csv', index = False)
    print("One table extracted and printed as Data Frame successfully")
else:
    print("No table found on page 1")
