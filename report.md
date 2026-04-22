# Local SLM App — Project Report

## What I Built
A fully offline AI API using Ollama + FastAPI that runs 3 language
models locally with zero internet dependency. Structured outputs
are enforced using Instructor + Pydantic schemas.

## Benchmark Results (Real Hardware Data)

| Model      | Size  | Avg Time | Avg Tok/s | Best For        |
|------------|-------|----------|-----------|-----------------|
| mistral    | 4.4GB | 343.72s  | 0.3 tok/s | Quality answers |
| llama3     | 4.7GB | 257.68s  | 0.4 tok/s | Balanced        |
| gemma:2b   | 1.7GB | 5.88s    | 14.2 tok/s| Speed           |

## Quality vs Speed Tradeoff
Gemma:2b is 47x faster than Mistral but produces shorter, simpler
answers. Mistral takes longer but gives more detailed, nuanced
responses. For production use, the right model depends on the task:
use Gemma for quick lookups, Mistral for complex reasoning.

## Privacy
All inference runs entirely on-device. No prompt, response, or user
data ever leaves the machine. This is critical for healthcare, legal,
and financial use cases where sending data to external APIs like
OpenAI would violate compliance requirements (HIPAA, GDPR, SOC2).

## Latency
- Gemma:2b: ~6 seconds average — acceptable for batch tasks
- Mistral: ~344 seconds — too slow for real-time use without a GPU
- A dedicated GPU would reduce these times by 10-20x

## Cost
- Cost per query: $0.00 (after hardware)
- OpenAI GPT-4o equivalent: ~$0.005 per query
- At 10,000 queries/month: $50 saved vs cloud APIs
- Break-even on local hardware investment: depends on usage volume

## Quantization (How Models Fit on a Laptop)
These models use GGUF format with Q4 quantization — model weights
are stored as 4-bit integers instead of 32-bit floats. This shrinks
file size by ~8x with only a small quality drop, making a 7B
parameter model fit in 4GB of RAM instead of 28GB.

## Conclusion
Local SLMs are production-viable for privacy-sensitive, cost-sensitive,
or offline use cases. The tradeoff is speed — without a GPU, larger
models are too slow for real-time use. Gemma:2b hits the sweet spot
for CPU-only inference.