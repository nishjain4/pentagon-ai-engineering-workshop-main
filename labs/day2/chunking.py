"""EXERCISE 1 (deck slides 6 to 8): chunk documents so a passage can be found, cited and deleted.

Each chunk is a dict with: id (unique, e.g. "policy-travel-v2#1"), doc_id, version, roles and text.
The text must begin with the document title. Split at blank lines first, then at sentences, so no
chunk is longer than max_chars (unless one sentence is). Nothing may be lost: the chunks together
contain every word of the document.
"""

import re

def chunk(doc: dict, max_chars: int = 600) -> list[dict]:
    
    doc_id = doc["id"]
    version = str(doc["version"])
    roles = list(doc["roles"])
    title = str(doc["title"]).strip()
    body = str(doc["text"]).strip()

    # Put the title at the beginning of every chunk.
    title_prefix = f"{title}\n"

    # Split paragraphs on blank lines.
    paragraphs = re.split(r"\n\s*\n", body)
    pieces: list[str] = []

    for paragraph in paragraphs:
        paragraph = paragraph.strip()
        if not paragraph:
            continue

        # Split paragraph text into sentences when possible.
        sentences = re.split(r"(?<=[.!?])\s+", paragraph)

        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue

            pieces.extend(_split_piece(sentence, max_chars))

    chunks: list[dict] = []

    for piece_index, piece in enumerate(pieces, start=1):
        text = f"{title_prefix}{piece.strip()}"

        chunks.append({
            "id": f"{doc_id}-v{version}#{piece_index}",
            "doc_id": doc_id,
            "version": doc["version"],
            "roles": roles,
            "text": text,
        })

    return chunks


def _split_piece(text: str, max_chars: int) -> list[str]:
    """Split text without losing words."""

    if len(text) <= max_chars:
        return [text]

    pieces: list[str] = []
    words = text.split()

    current = ""

    for word in words:
        if not current:
            current = word
        elif len(current) + 1 + len(word) <= max_chars:
            current += " " + word
        else:
            pieces.append(current)
            current = word

    if current:
        pieces.append(current)

    return pieces
