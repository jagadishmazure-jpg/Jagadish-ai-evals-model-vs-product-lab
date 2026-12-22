# AI Evals Model vs Product Lab

By Aventure Cloud

## Recruiter summary

Model evals as a leaderboard filter, product evals as the decision: a fictional benchmark winner loses on fictional insurance and support cases that test escalation, policy, and brand rules. Offline, deterministic, standard library only, fictional data. 16 tests.

## Architecture

```mermaid
flowchart LR
  Leaderboard[General leaderboard] --> Filter[Filter to top 4]
  Filter --> Suite[Product eval suite]
  Suite --> Winner[Product winner, not leaderboard winner]
```

## How it works

Core logic lives in `src/` as small dataclasses and pure functions. `demo.py` prints a worked example; `eval_gate.py` checks real behaviour including reject and bypass cases and exits non-zero on failure. Knowledge notes are in `knowledge/`.

## Real run output

`python3 demo.py`:

```text
Fictional leaderboard (general benchmark):
- Model-Apex: 0.95
- Model-Bravo: 0.91
- Model-Cedar: 0.87
- Model-Delta: 0.82
- Model-Ember: 0.78
- Model-Fable: 0.71

Shortlist after leaderboard filter (top 4): ['Model-Apex', 'Model-Bravo', 'Model-Cedar', 'Model-Delta']

Product eval suite (fictional insurance/support cases):
- Model-Apex: 0/3 passed = 0.0
- Model-Bravo: 3/3 passed = 1.0
- Model-Cedar: 3/3 passed = 1.0
- Model-Delta: 0/3 passed = 0.0

Leaderboard winner: Model-Apex
Product winner:     Model-Bravo
Benchmark illusion present: True

Evaluation hierarchy:
  Level 1: Model capability - General benchmarks and leaderboards; use as a filter only.
  Level 2: Domain benchmarks - Closer to the domain, still not your product.
  Level 3: Production readiness - Guardrails, safety, policy and escalation behaviour.
  Level 4: Product framework + continuous improvement - Your cases, your rules, measured continuously; spend most time here.
```

`python3 eval_gate.py`:

```text
PASS: leaderboard filter narrows to top 4
PASS: weakest models filtered out
PASS: benchmark winner loses on product cases
PASS: product winner is Model-Bravo
PASS: benchmark illusion detected
PASS: forbidden promise blocks pass (bypass rejected)
PASS: top_n=0 rejected
PASS: out-of-range score rejected
PASS: hierarchy has 4 levels ending in product framework
GATE: PASS
```

## How to run

```bash
python3 demo.py
python3 eval_gate.py
python3 -m pytest -q   # with PYTHONPATH=src, or uv run --with pytest python -m pytest -q
```

## Honest limits

Fictional, offline, shown-not-run against any live system. Canned responses stand in for model calls; rubric scoring here is simple phrase matching, a deterministic stand-in for human or judge-based scoring. Nothing is deployed.
