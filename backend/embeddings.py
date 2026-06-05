import numpy as np
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def generate_embeddings(chunks):

    embeddings = embedding_model.encode(
        chunks
    )

    np.save(
        "data/embeddings.npy",
        embeddings
    )

    return embeddings