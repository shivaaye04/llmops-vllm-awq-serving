import os

MOCK_MODE = os.getenv("MOCK_MODE", "true").lower() == "true"
VLLM_URL = os.getenv("VLLM_URL", "http://localhost:8000")
MODEL_NAME = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-7B-Instruct-AWQ")
API_KEY = os.getenv("API_KEY", "")
SEMANTIC_CACHE = os.getenv("SEMANTIC_CACHE", "false").lower() == "true"
CACHE_THRESHOLD = float(os.getenv("CACHE_THRESHOLD", "0.85"))

if not MOCK_MODE and not API_KEY:
    raise RuntimeError("API_KEY is required when MOCK_MODE=false")