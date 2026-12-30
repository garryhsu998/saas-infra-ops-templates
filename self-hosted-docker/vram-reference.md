# Local LLM Production VRAM Quick Reference (Q4_K_M + KV Cache)

| Model | Weights (Q4_K_M) | 8K Context (1 user) | 32K Context (4 concurrent, FP16 KV) | 32K Context (4 concurrent, Q8_0 KV) | Recommended GPU |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Llama 3.1 8B | ~4.9 GB | ~7.2 GB | ~12.8 GB | ~9.8 GB | 12–16 GB (RTX 4070 / 4060 Ti 16G) |
| DeepSeek-R1 / Qwen 32B | ~18.6 GB | ~22.0 GB | ~34.5 GB | ~27.8 GB | 24 GB (single) / 48 GB (multi-user) |
| Llama 3.3 70B | ~40.5 GB | ~45.2 GB | ~61.0 GB | ~52.4 GB | 2x RTX 3090/4090 or 1x A100 80GB |

Calculate exact concurrency, context length, and cloud GPU hourly cost interactively:
👉 **[https://inframath.com/llm-vram-calculator](https://inframath.com/llm-vram-calculator)**
