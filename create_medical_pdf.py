
import xml.etree.ElementTree as ET
from pathlib import Path
from html import unescape
from html.parser import HTMLParser
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)


XML_FOLDER = Path("data/medical_xml")
OUTPUT_FOLDER = Path("data/medical_pdfs")
OUTPUT_FILE = OUTPUT_FOLDER / "medical_textbook.pdf"


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        if data.strip():
            self.parts.append(data.strip())

    def get_text(self):
        return " ".join(self.parts)


def extract_text(element):
    if element is None:
        return ""

    raw_html = "".join(element.itertext())
    parser = TextExtractor()
    parser.feed(unescape(raw_html))
    return " ".join(parser.parts).strip()


def main():
    xml_files = list(XML_FOLDER.glob("*.xml"))

    if not xml_files:
        raise FileNotFoundError(
            "No XML file found inside data/medical_xml"
        )

    xml_file = xml_files[0]
    print(f"Reading: {xml_file.name}")

    tree = ET.parse(xml_file)
    root = tree.getroot()

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    heading_style = styles["Heading2"]

    body_style = ParagraphStyle(
        "MedicalBody",
        parent=styles["BodyText"],
        leading=14,
        spaceAfter=8
    )

    story = []

    story.append(Paragraph(
        "MedlinePlus Medical Health Topics",
        title_style
    ))

    story.append(Spacer(1, 0.3 * inch))

    story.append(Paragraph(
        "Source: MedlinePlus, National Library of Medicine (NLM)",
        body_style
    ))

    story.append(Spacer(1, 0.3 * inch))

    count = 0

    for topic in root.iter("health-topic"):

        if topic.get("language", "").lower() != "english":
            continue

        title = topic.get("title", "Unknown Topic")
        summary = extract_text(topic.find("full-summary"))

        if not summary:
            continue

        story.append(Paragraph(
            escape(title),
            heading_style
        ))

        story.append(Paragraph(
            escape(summary),
            body_style
        ))

        story.append(Spacer(1, 0.2 * inch))
        count += 1

    if count == 0:
        raise ValueError(
            "No English health topics with summaries were found."
        )

    document = SimpleDocTemplate(
        str(OUTPUT_FILE),
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch
    )

    document.build(story)

    print(f"Total medical topics: {count}")
    print(f"PDF created successfully: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
