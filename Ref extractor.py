import re

# --------- INPUT FILES ----------
DISCUSSION_FILE = "discussion.txt"
REFERENCE_FILE = "references.txt"
OUTPUT_FILE = "extracted_refs.txt"


def extract_citations(text):
    """
    Extract (Author, Year) pairs from discussion text.
    Handles:
    - (Smith et al., 2020)
    - Smith et al. (2020)
    - (Smith, 2019; Rahman et al., 2021)
    """
    citations = set()

    # Pattern 1: (Author et al., 2020) or (Author, 2020)
    bracket_pattern = re.findall(r'\(([^()]+?,\s*\d{4})\)', text)

    # Pattern 2: Author et al. (2020)
    narrative_pattern = re.findall(r'([A-Z][A-Za-z]+(?: et al\.)?)\s*\((\d{4})\)', text)

    # Process bracket citations
    for item in bracket_pattern:
        parts = item.split(';')
        for part in parts:
            match = re.search(r'([A-Z][A-Za-z]+).*?(\d{4})', part)
            if match:
                citations.add((match.group(1), match.group(2)))

    # Process narrative citations
    for author, year in narrative_pattern:
        citations.add((author.replace(" et al.", ""), year))

    return citations


def match_references(citations, reference_lines):
    """
    Match extracted citations with full reference list.
    """
    matched_refs = []

    for ref in reference_lines:
        for author, year in citations:
            if re.search(rf'\b{author}\b', ref, re.IGNORECASE) and year in ref:
                matched_refs.append(ref.strip())
                break

    return sorted(set(matched_refs))


def main():
    # Read discussion text
    with open(DISCUSSION_FILE, 'r', encoding='utf-8') as f:
        discussion_text = f.read()

    # Read reference list
    with open(REFERENCE_FILE, 'r', encoding='utf-8') as f:
        reference_lines = f.readlines()

    # Extract citations
    citations = extract_citations(discussion_text)

    print(f"Detected {len(citations)} unique in-text citations")

    # Match references
    extracted_references = match_references(citations, reference_lines)

    # Write output
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        for ref in extracted_references:
            f.write(ref + "\n")

    print(f"Extracted {len(extracted_references)} references")
    print(f"Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()