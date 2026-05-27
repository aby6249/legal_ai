import re


def chunk_legal_document(text):

    pattern = r'(\n\d+(\.\d+)*\s+[A-Z][^\n]+)'

    matches = list(re.finditer(pattern, text))

    clauses = []

    for i, match in enumerate(matches):

        start = match.start()

        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)

        clause_text = text[start:end].strip()

        heading = match.group().strip()

        clause_number = heading.split()[0]

        title = " ".join(heading.split()[1:])

        clauses.append({
            "clause_number": clause_number,
            "title": title,
            "content": clause_text
        })

    return clauses