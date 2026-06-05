import pickle

def create_chunks(text):

    chunk_size = 500
    overlap = 100

    chunks = []

    for i in range(
        0,
        len(text),
        chunk_size - overlap
    ):

        chunk = text[i:i + chunk_size]

        chunks.append(chunk)

    with open(
        "data/chunks.pkl",
        "wb"
    ) as f:

        pickle.dump(
            chunks,
            f
        )

    return chunks