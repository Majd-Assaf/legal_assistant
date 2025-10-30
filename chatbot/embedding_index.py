import faiss, sqlite3, json
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB_PATH = BASE / "meta.db"
INDEX_PATH = BASE / "faiss.index"

class EmbeddingIndex:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.dim = self.model.get_sentence_embedding_dimension()
        if INDEX_PATH.exists():
            self.index = faiss.read_index(str(INDEX_PATH))
        else:
            self.index = faiss.IndexFlatL2(self.dim)

    def _connect(self):
        # Open a new connection per call and ensure schema exists
        conn = sqlite3.connect(str(DB_PATH))
        c = conn.cursor()
        c.execute(
            """
            CREATE TABLE IF NOT EXISTS docs (
                id INTEGER PRIMARY KEY,
                filename TEXT,
                chunk_index INTEGER,
                text TEXT,
                extra TEXT
            )
            """
        )
        conn.commit()
        return conn

    def add_texts(self, texts, filename):
        vectors = self.model.encode(texts, convert_to_numpy=True).astype(np.float32)
        self.index.add(vectors)
        conn = self._connect()
        try:
            c = conn.cursor()
            start_id = c.execute("SELECT IFNULL(MAX(id),0)+1 FROM docs").fetchone()[0]
            for i, t in enumerate(texts):
                c.execute(
                    "INSERT INTO docs (id, filename, chunk_index, text, extra) VALUES (?, ?, ?, ?, ?)",
                    (start_id + i, filename, i, t, json.dumps({}))
                )
            conn.commit()
        finally:
            conn.close()
        faiss.write_index(self.index, str(INDEX_PATH))

    def query(self, question, top_k=5):
        qv = self.model.encode([question], convert_to_numpy=True).astype(np.float32)
        D, I = self.index.search(qv, top_k)
        results = []
        conn = self._connect()
        try:
            c = conn.cursor()
            for idx in I[0]:
                if idx < 0:
                    continue
                r = c.execute(
                    "SELECT filename, chunk_index, text FROM docs WHERE id=?",
                    (int(idx),)
                ).fetchone()
                if r:
                    results.append({"filename": r[0], "chunk_index": r[1], "text": r[2]})
            return results
        finally:
            conn.close()
