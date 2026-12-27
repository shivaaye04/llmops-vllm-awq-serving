import httpx
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from app import config
from app.cache import SemanticCache

app = FastAPI(title="vLLM AWQ Serving API")
cache = SemanticCache(config.SEMANTIC_CACHE, config.CACHE_THRESHOLD)


class Request(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    max_tokens: int = Field(default=128, ge=1, le=512)


@app.get("/health")
def health():
    return {"status": "ok", "mock_mode": config.MOCK_MODE}


@app.post("/generate")
def generate(req: Request, x_api_key: str = Header(default="")):
    if config.API_KEY and x_api_key != config.API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    cached = cache.get(req.prompt, req.max_tokens)
    if cached is not None:
        return {"answer": cached, "cached": True}

    if config.MOCK_MODE:
        answer = f"[mock] {req.prompt}"
    else:
        try:
            r = httpx.post(
                f"{config.VLLM_URL}/v1/chat/completions",
                json={
                    "model": config.MODEL_NAME,
                    "messages": [{"role": "user", "content": req.prompt}],
                    "max_tokens": req.max_tokens,
                },
                timeout=60,
            )
            r.raise_for_status()
        except httpx.HTTPError:
            raise HTTPException(status_code=502, detail="vLLM server error")
        answer = r.json()["choices"][0]["message"]["content"]

    cache.put(req.prompt, req.max_tokens, answer)
    return {"answer": answer, "cached": False}