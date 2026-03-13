from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

class Retriever:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.texts = []
        self.index = None

    def add_document(self, text):
        self.texts.append(text)
        self._update_index()

    def _update_index(self):
        embeddings = self.model.encode(self.texts)
        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(np.array(embeddings, dtype="float32"))

    def search(self, query, top_k=3):
        if not self.texts or self.index is None:
            return "No documents available."
        query_vec = self.model.encode([query])
        D, I = self.index.search(np.array(query_vec, dtype="float32"), top_k)
        return " ".join([self.texts[i] for i in I[0]])
