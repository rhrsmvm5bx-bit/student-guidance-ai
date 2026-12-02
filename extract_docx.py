from docx import Document
import json

document = Document("sample.docx")

extracted_data = []

for paragraph_index, paragraph in enumerate(document.paragraphs, start=1):

    text = paragraph.text.strip()
    style = paragraph.style.name

    if text:

        if style == "Title" or style.startswith("Heading"):
            content_type = "heading"
        else:
            content_type = "paragraph"

        extracted_data.append({
            "document": "sample.docx",
            "type": "text",
            "content_type": content_type,
            "location": {
                "paragraph": paragraph_index
            },
            "content": text
        })

        print(content_type, ":", text)

for table_index, table in enumerate(document.tables, start=1):

    table_data = []

    for row in table.rows:
        row_data = []

        for cell in row.cells:
            row_data.append(cell.text.strip()) 
        table_data.append(row_data)

    extracted_data.append({
        "document": "sample.docx",
        "type": "table",
        "content_type": "tabular_data",
        "location": {
            "table": table_index
        },
        "content": table_data
    })

with open("docx_metadata.json", "w", encoding="utf-8") as json_file:
    json.dump(extracted_data, json_file, indent=4, ensure_ascii=False)

print("DOCX metadata successfully saved!")

