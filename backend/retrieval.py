import pickle
import faiss
from sentence_transformers import SentenceTransformer

#Load chunks
with open(
    "data/chunks.pkl",
    "rb"
) as f:
    chunks = pickle.load(f)

#Load FAISS index
index = faiss.read_index(
    "vector_db/faiss_index.idx"
)

#Load embedding model
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

while True:
    question = input(
        "\nAsk a question (or type 'exit' to quit): "
    )
    if question.lower() == "exit":
        break

    #convert question to embedding
    question_embedding = model.encode(
        [question]
    ).astype(
        "float32"
    )

    #Search FAISS index
    distances, indices = index.search(
        question_embedding, k=1
    )

    print("Indices:", indices)
    print("Distances:", distances)

    print("\nRetrieved Context:\n")

    for idx in indices[0]:
        print(chunks[idx])
