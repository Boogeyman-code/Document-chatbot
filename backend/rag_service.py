import pickle
import faiss
import requests

from embeddings import embedding_model

MAX_QUESTION_LENGTH = 1000


class OllamaConnectionError(ConnectionError):
    pass


class OllamaTimeoutError(TimeoutError):
    pass


class RAGProcessingError(RuntimeError):
    pass


def get_answer(question):
    question = question.strip()[:MAX_QUESTION_LENGTH]

    try:
        # Reload latest chunks
        with open("data/chunks.pkl", "rb") as f:
            chunks = pickle.load(f)

        # Reload latest FAISS index
        index = faiss.read_index(
            "vector_db/faiss_index.idx"
        )

        question_embedding = embedding_model.encode(
            [question]
        ).astype("float32")

        distances, indices = index.search(
            question_embedding,
            k=3
        )

        context = "\n\n".join(
            [chunks[i] for i in indices[0]]
        )

        prompt = f"""Answer the question using only the context below. If not found, say 'I could not find that information in the uploaded document.'

Context: {context}

Question: {question}
Answer:"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "tinyllama",
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )

        print("Ollama Response:", response.json())

        result = response.json().get("response", "").strip()
        return result if result else "I could not find that information in the uploaded document."
    
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Missing required file: {str(e)}. Please upload a document first.")
    except requests.exceptions.ConnectionError:
        raise OllamaConnectionError("Cannot connect to Ollama. Make sure Ollama is running on localhost:11434")
    except requests.exceptions.Timeout:
        raise OllamaTimeoutError("Ollama request timed out. Please try again.")
    except (FileNotFoundError, OllamaConnectionError, OllamaTimeoutError):
        raise
    except Exception as e:
        raise RAGProcessingError(f"Error processing question: {str(e)}") from e