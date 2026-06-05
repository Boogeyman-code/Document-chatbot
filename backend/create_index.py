import faiss
import numpy as np
import os

def create_faiss_index():

    with open("data/embeddings.npy", "rb") as f:
        embeddings = np.load(f).copy()
        dimension = embeddings.shape[1]
        index = faiss.IndexFlatL2(dimension)
        index.add(embeddings.astype(np.float32))

    os.makedirs(
        "vector_db",
        exist_ok=True
    )

    faiss.write_index(
        index,
        "vector_db/faiss_index.idx"
    )

    return index.ntotal