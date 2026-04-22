import time
import requests
import json

# The 3 models we're testing
MODELS = ["mistral", "llama3", "gemma:2b"]

# 3 different types of prompts to test quality
PROMPTS = [
    "Explain what recursion is in programming in 2 sentences.",
    "What is the capital of Australia?",
    "Write a Python function to check if a number is even.",
]

results = []

print("=" * 60)
print("BENCHMARKING 3 LOCAL MODELS")
print("=" * 60)

for model in MODELS:
    print(f"\nTesting model: {model}")
    print("-" * 40)

    for prompt in PROMPTS:
        print(f"  Prompt: {prompt[:45]}...")

        start = time.time()

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            }
        )

        elapsed = time.time() - start
        data = response.json()

        tokens = data.get("eval_count", 0)
        tok_per_sec = round(tokens / elapsed, 1) if elapsed > 0 else 0

        result = {
            "model": model,
            "prompt": prompt[:45],
            "time_sec": round(elapsed, 2),
            "tokens": tokens,
            "tokens_per_sec": tok_per_sec,
            "response": data.get("response", "")[:120],
        }

        results.append(result)
        print(f"  Time: {result['time_sec']}s | Tokens: {tokens} | Speed: {tok_per_sec} tok/s")

# Print final summary table
print("\n")
print("=" * 60)
print("FINAL RESULTS SUMMARY")
print("=" * 60)
print(f"{'Model':<14} {'Avg Time':>10} {'Avg Tok/s':>10}")
print("-" * 40)

for model in MODELS:
    model_results = [r for r in results if r["model"] == model]
    avg_time = round(sum(r["time_sec"] for r in model_results) / len(model_results), 2)
    avg_toks = round(sum(r["tokens_per_sec"] for r in model_results) / len(model_results), 1)
    print(f"{model:<14} {avg_time:>9}s {avg_toks:>9} tok/s")

# Save results to a file for your report
with open("benchmark_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nResults saved to benchmark_results.json")
print("Benchmark complete!")