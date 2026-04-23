from docx import Document
import time

document = Document()
table = document.add_table(rows=100, cols=100)

start = time.time()
table._cells
end = time.time()
print(f"table._cells 1st: {end - start:.4f}s")

start = time.time()
table._cells
end = time.time()
print(f"table._cells 2nd: {end - start:.4f}s")
