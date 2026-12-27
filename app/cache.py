from collections import deque


class SemanticCache:
    def __init__(self, semantic: bool, threshold: float, max_size: int = 1000):
        self.model = None
        if semantic:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.threshold = threshold if semantic else 1.0
        self.items = deque(maxlen=max_size)

    def _key(self, prompt: str):
        if self.model:
            return self.model.encode(prompt, normalize_embeddings=True)
        return prompt.strip().lower()

    def get(self, prompt: str, max_tokens: int):
        key = self._key(prompt)
        for old_key, old_max, answer in list(self.items):
            if old_max != max_tokens:
                continue
            score = float(key @ old_key) if self.model else float(key == old_key)
            if score >= self.threshold:
                return answer
        return None

    def put(self, prompt: str, max_tokens: int, answer: str):
        self.items.append((self._key(prompt), max_tokens, answer))
