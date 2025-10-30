import os
from llama_cpp import Llama

class LocalLLM:
    def __init__(self, model_path="models/ggml-model.bin"):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found: {model_path}")
        self.llm = Llama(model_path=model_path, n_ctx=2048)

    def generate(self, prompt, max_tokens=512):
        res = self.llm(prompt, max_tokens=max_tokens, temperature=0.0)
        return res["choices"][0]["text"].strip()
