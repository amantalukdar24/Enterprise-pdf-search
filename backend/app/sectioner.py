import re

def split_into_sections(pages):
    sections = []
    current_section = ""

    chapter_pattern = re.compile(r"^\d+(\.\d+)*\s+[A-Z]")

    for page in pages:
        lines = page.split("\n")
        for line in lines:
            if chapter_pattern.match(line.strip()):
                if current_section:
                    sections.append(current_section.strip())
                current_section = line
            else:
                current_section += "\n" + line

    if current_section:
        sections.append(current_section.strip())

    return sections
