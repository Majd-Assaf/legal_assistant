from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from pathlib import Path
import os, uuid

from .doc_ingest import parse_file, chunk_text
from .embedding_index import EmbeddingIndex
#from .llm_client import LocalLLM

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

EMB = EmbeddingIndex()
# LLM = LocalLLM("models/ggml-model.bin")

@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser])
def ingest(request):
    file = request.FILES.get("file")
    if not file:
        return Response({"error": "no file"}, status=400)
    dest = UPLOAD_DIR / f"{uuid.uuid4().hex}_{file.name}"
    with open(dest, "wb") as f:
        for chunk in file.chunks():
            f.write(chunk)
    text = parse_file(dest)
    chunks = chunk_text(text)
    EMB.add_texts(chunks, filename=file.name)
    return Response({"status": "ok", "chunks": len(chunks)})

@api_view(["POST"])
def chat(request):
    q = request.data.get("question")
    if not q:
        return Response({"error": "no question"}, status=400)
    #contexts = EMB.query(q, top_k=5)
    #ctx_text = "\n\n".join(f"[{c['filename']}#{c['chunk_index']}] {c['text']}" for c in contexts)
    #prompt = f"You are a legal assistant specialized in Civil and Personal Status Law.\n\nContext:\n{ctx_text}\n\nUser question: {q}\nProvide an informative answer with references."
    #answer = LLM.generate(prompt)
    return Response({"answer": "answer", "sources": "contexts"})
