from pptx import Presentation
from pptx.util import Inches

presentation = Presentation()

# Slide 1
slide = presentation.slides.add_slide(
    presentation.slide_layouts[1]
)

slide.shapes.title.text = "Introduction to Artificial Intelligence"

slide.placeholders[1].text = (
    "AI enables machines to perform tasks that normally "
    "require human intelligence."
)
rows = 3
cols = 4
left = Inches(1)     # distance from left edge of slide
top = Inches(1.5)    # distance from top edge of slide
width = Inches(8)    # total table width
height = Inches(2)   # initial total table height (auto-expands if text wraps)

table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
table = table_shape.table

# Optional: populate cells
table.cell(0, 0).text = "Header 1"
table.cell(0, 1).text = "Header 2"
table.cell(1, 0).text = "Row 1, Col 1"

# Slide 2
slide = presentation.slides.add_slide(
    presentation.slide_layouts[1]
)

slide.shapes.title.text = "Machine Learning"

slide.placeholders[1].text = (
    "Machine Learning allows systems to learn patterns "
    "from data."
)

# Save the presentation
presentation.save("sample.pptx")

print("Sample PowerPoint created successfully!")