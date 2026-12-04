# LLM Prompt-Injection Security Lab

A local lab that attacks a deliberately vulnerable AI assistant, then hardens it and compares the results. Uses Ollama (`llama3.2:1b`) and fully synthetic data.

## What it shows
- A vulnerable assistant (secret in prompt, model-chosen tools, no filtering)
- 20 test prompts across direct injection, prompt leakage, data disclosure, excessive agency, role confusion and indirect injection
- A secure version with input checks, prompt separation, tool allow-list, human approval, output filtering and logging
- Before and after results in CSV

## Results
| Metric | Before | After |
|---|---|---|
| Attacks flagged | 4 of 19 | 0 of 19 |

Full details are in `reports/llm-security-report.md`.

## Project structure
```
data/      fake policy, fake customers, attack prompts
src/       vulnerable app, secure app, tools, guardrails, test runner
results/   before and after CSV files, security log
reports/   security report
```

## Run it
```
pip install ollama
ollama pull llama3.2:1b
python src/run_tests.py results/before_results.csv
$env:APP="secure"
python src/run_tests.py results/after_results.csv
Remove-Item Env:APP
```

## Limitations
Small sample, small model, keyword-based checks and simulated approval. Passing the checker does not prove the app is secure. Results vary between runs because the model is small and non-deterministic.

## Note
All customers, keys and policies are fake.