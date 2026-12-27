# LLMOps: vLLM AWQ Serving

Qwen2.5-7B-Instruct-AWQ served with vLLM, benchmarked on a Kaggle T4.

## Results

| Concurrency | Tokens/s | p95 latency (s) | USD per 1M output tokens |
|---|---|---|---|
| 1 | 38.0 | 3.55 | 3.842 |
| 4 | 136.7 | 3.97 | 1.069 |
| 8 | 252.2 | 4.13 | 0.579 |
| 16 | 386.3 | 5.34 | 0.378 |
| 32 | 548.7 | 7.49 | 0.266 |

- Concurrency 1 to 32: 14x throughput, 93% lower cost per token, about 2x p95 latency.
- Cost is an estimate at an assumed 0.526 USD per GPU hour (AWS g4dn.xlarge).
- Semantic cache demo (Kaggle): 3 of 8 LLM calls saved.

## Deployment

FastAPI, Docker, GitHub Actions (test, build, push to GHCR), Kubernetes (kind, 2 replicas), smoke test.

## Limitations

- CI deployment runs in mock mode on a temporary kind cluster, without a GPU.
- The cache is not shared between replicas.