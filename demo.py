import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
from ai_evals_model_vs_product.core import *

models=fictional_models()
print("Fictional leaderboard (general benchmark):")
for m in sorted(models,key=lambda x:-x.leaderboard_score):
    print(f"- {m.name}: {m.leaderboard_score:.2f}")
shortlist=filter_by_leaderboard(models,top_n=4)
print(f"\nShortlist after leaderboard filter (top 4): {[m.name for m in shortlist]}")

cases=fictional_cases()
results=run_product_suite(shortlist,cases)
print("\nProduct eval suite (fictional insurance/support cases):")
for name,r in results.items():
    print(f"- {name}: {r['passed']}/{r['cases']} passed = {r['pass_rate']}")
report=hierarchy_report(results,shortlist)
print(f"\nLeaderboard winner: {report['leaderboard_winner']}")
print(f"Product winner:     {report['product_winner']}")
print(f"Benchmark illusion present: {report['benchmark_illusion']}")
print("\nEvaluation hierarchy:")
for lvl in report["levels"]:
    print(f"  Level {lvl['level']}: {lvl['name']} - {lvl['note']}")
