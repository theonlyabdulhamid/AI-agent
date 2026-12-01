def chunk_text(text, overlap=50):
    words = text.split()
    total_words = len(words)

    chunk_size = min(500, max(100, total_words // 4))
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap value")
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i : i + chunk_size])
        chunks.append(chunk)
    return chunks
