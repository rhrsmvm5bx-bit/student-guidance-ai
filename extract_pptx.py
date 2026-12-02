from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
import os
import json

presentation = Presentation("sample.pptx")
extracted_data=[] 

for slide_number, slide in enumerate(presentation.slides, start=1):
    print(f"\nSlide {slide_number}:")
    img_counter=0
    for shape in slide.shapes:
        if shape.has_text_frame and shape.text.strip():
            print(shape.text)
            extracted_data.append({
                "document": "sample.pptx",
                "type": "text",
                "content_type": "paragraph",
                "location": {
                    "slide": slide_number
                },
                "content": shape.text
            })
            
        elif shape.has_table:
            print("Table:")
            table_data=[]
            for row in shape.table.rows:
                row_data = []

                for cell in row.cells:
                    row_data.append(cell.text)
                table_data.append(row_data)
                print(row_data)
            extracted_data.append({
                "document": "sample.pptx",
                "type": "table",
                "content_type": "tabular_data",
                "location": {
                    "slide": slide_number
                },
                "content": table_data
            })

        elif shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            print("Image found!")

            img_counter += 1

            image = shape.image
            image_bytes = image.blob
            image_extension = image.ext

            file_name = f"slide_{slide_number}_img_{img_counter}.{image_extension}"

            os.makedirs("extracted_pptx_images", exist_ok=True)

            image_path = os.path.join("extracted_pptx_images", file_name)

            with open(image_path, "wb") as image_file:
                image_file.write(image_bytes)

            name = shape.name
            width = shape.width
            height = shape.height

            print(name, width, height, image_extension)
            print(f"Saved image: {image_path}")

            extracted_data.append({
                "document": "sample.pptx",
                "type": "image",
                "content_type": "picture",
                "location": {
                    "slide": slide_number
                },
                "content": {
                    "path": image_path,
                    "name": name,
                    "width": width,
                    "height": height,
                    "extension": image_extension
                }
            })
with open("pptx_metadata.json", "w", encoding="utf-8") as json_file:
    json.dump(extracted_data, json_file, indent=4, ensure_ascii=False)

print("\nMetadata successfully saved to pptx_metadata.json")