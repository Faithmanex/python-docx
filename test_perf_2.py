from docx import Document
import time

document = Document()
table = document.add_table(rows=100, cols=100)

start = time.time()
for row in table.rows:
    for cell in row.cells:
        pass
end = time.time()
print(f"Iterating table.rows.cells: {end - start:.4f}s")
