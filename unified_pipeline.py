
import os
import json

def create_record(document , file_type , item_type, content_type , location , content): 
    record ={
        "document": document,
        "file_type": file_type,
        "type": item_type,
        "content_type": content_type,
        "location": location,
        "content": content
    }
    return record 

def convert_pdf_text(pdf_records):
    unified_records = []
    for record in pdf_records:
        record_location = {
            "page": record.get("page_number"),
            "bbox": record.get("bbox")
        }
        unified_record = create_record(
            document="lecture.pdf",
            file_type="pdf",
            item_type="text",
            content_type="paragraph",
            location=record_location,
            content=record.get("text")
        )
        unified_records.append(unified_record)          
    return unified_records


def convert_pdf_image(pdf_records):
    unified_records = []
    for record in pdf_records:
        record_location = {
            "page": record.get("page_number"),
            "bbox": record.get("bbox")
        }
        unified_record = create_record(
            document="lecture.pdf",
            file_type="pdf",
            item_type="image",
            content_type="picture",
            location=record_location,
            content=os.path.join("extracted_images", record.get("file_name"))
        )
        unified_records.append(unified_record)          
    return unified_records

def process_pdf (text_records, image_records):
    unified_pdf_text_records = convert_pdf_text(text_records)
    unified_pdf_image_records = convert_pdf_image(image_records)
    return unified_pdf_text_records + unified_pdf_image_records

def convert_pptx(pptx_records):
    unified_records = []
    for record in pptx_records:

        unified_record = create_record(
            document="sample.pptx",
            file_type="pptx",
            item_type=record.get("type"),
            content_type=record.get("content_type"),
            location=record.get("location"),
            content=record.get("content")
        )
        unified_records.append(unified_record)          
    return unified_records

def convert_docx(docx_records):
    unified_records = []
    for record in docx_records:

        unified_record = create_record(
            document=record.get("document"),
            file_type="docx",
            item_type=record.get("type"),
            content_type=record.get("content_type"),
            location=record.get("location"),
            content=record.get("content")
        )
        unified_records.append(unified_record)          
    return unified_records

with open("text_metadata.json", "r", encoding="utf-8") as f:
    pdf_text_records = json.load(f)

with open("image_metadata.json", "r", encoding="utf-8") as f:
    pdf_image_records = json.load(f)

with open("pptx_metadata.json", "r", encoding="utf-8") as f:
    pptx_records = json.load(f)

with open("docx_metadata.json", "r", encoding="utf-8") as f:
    docx_records = json.load(f)

unified_pdf_records = process_pdf(pdf_text_records, pdf_image_records)
unified_pptx_records = convert_pptx(pptx_records)
unified_docx_records = convert_docx(docx_records)

all_unified_records = (
    unified_pdf_records + unified_pptx_records + unified_docx_records
)

with open("unified_metadata.json", "w", encoding="utf-8") as json_file:
    json.dump(all_unified_records, json_file, indent=4, ensure_ascii=False)


# pdf_text_only = [
#     record for record in all_unified_records
#     if record["file_type"] == "pdf"
#     and record["type"] == "text"
# ]

# page_one_records = [
#     record for record in pdf_text_only
#     if record["location"]["page"] == 1
# ]

# page_two_records = [
#     record for record in pdf_text_only
#     if record["location"]["page"] == 2
# ]

# for record in page_two_records:
#     print(record["content"])


def group_text_by_page(unified_records):
    grouped_text = {}
    for record in unified_records:
        if record["file_type"] == "pdf" and record["type"] == "text":
            page_number = record["location"]["page"]
            if page_number not in grouped_text:
                grouped_text[page_number] = []
            grouped_text[page_number].append(record["content"])
    return grouped_text


def create_chunks(grouped_pages, chunk_size=1000, overlap=100):
    chunks = []
    for page_number, texts in grouped_pages.items():
        chunk_id = 1
        full_text = "\n".join(texts)
        start_index = 0
        while start_index < len(full_text):
            chunk = full_text[start_index:start_index + chunk_size]
            chunks.append({
                "document": "lecture.pdf",
                "file_type": "pdf",
                "chunk_id": "pdf_page_" + str(page_number) + "_chunk_" + str(chunk_id),
                "page": page_number,
                "chunk": chunk
            })
            chunk_id += 1
            start_index += chunk_size - overlap  # Move start index forward with overlap
    return chunks

grouped_pages = group_text_by_page(all_unified_records)

all_chunks = create_chunks(grouped_pages)

with open("pdf_chunks.json", "w", encoding="utf-8") as json_file:
    json.dump(all_chunks, json_file, indent=4, ensure_ascii=False)