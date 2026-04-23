from docx import Document
import time

document = Document()
table = document.add_table(rows=100, cols=100)

start = time.time()
print(table.cell(50, 50).text)
end = time.time()
print(f"cell(): {end - start:.4f}s")

start = time.time()
print(table.column_cells(50)[50].text)
end = time.time()
print(f"column_cells(): {end - start:.4f}s")

start = time.time()
print(table.row_cells(50)[50].text)
end = time.time()
print(f"row_cells(): {end - start:.4f}s")
