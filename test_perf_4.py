from docx import Document
import time

document = Document()
table = document.add_table(rows=100, cols=100)

start = time.time()
print(table.cell(50, 50).text)
end = time.time()
print(f"cell(): {end - start:.4f}s")

start = time.time()
print(table.cell(51, 50).text)
end = time.time()
print(f"cell() again: {end - start:.4f}s")

start = time.time()
print(table.cell(99, 99).text)
end = time.time()
print(f"cell() end: {end - start:.4f}s")
