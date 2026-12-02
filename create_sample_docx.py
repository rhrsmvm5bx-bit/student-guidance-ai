from docx import Document

# Create a new Word document
document = Document()

# Add a title
document.add_heading("Introduction to Artificial Intelligence", level=0)

# Add a paragraph
document.add_paragraph(
    "Artificial Intelligence enables machines to perform "
    "tasks that normally require human intelligence."
)

# Add a heading
document.add_heading("Machine Learning", level=1)

# Add another paragraph
document.add_paragraph(
    "Machine Learning allows systems to learn patterns "
    "from data without being explicitly programmed."
)

# Add another heading
document.add_heading("AI Applications", level=1)

# Create a table with 3 rows and 2 columns
table = document.add_table(rows=1, cols=2)
table.style = "Table Grid"

# Add table headers
header_cells = table.rows[0].cells
header_cells[0].text = "Application"
header_cells[1].text = "Description"

# Add first data row
row = table.add_row().cells
row[0].text = "Healthcare"
row[1].text = "Medical diagnosis assistance"

# Add second data row
row = table.add_row().cells
row[0].text = "Education"
row[1].text = "Personalized learning"

# Save document
document.save("sample.docx")

print("Sample Word document created successfully!")