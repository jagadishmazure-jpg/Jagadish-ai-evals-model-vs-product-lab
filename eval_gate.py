import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
from ai_evals_model_vs_product.core import *

failures=[]
def check(name,cond):
    print(f"{'PASS' if cond else 'FAIL'}: {name}")
    if not cond: failures.append(name)

models=fictional_models(); shortlist=filter_by_leaderboard(models,top_n=4)
check("leaderboard filter narrows to top 4", [m.name for m in shortlist]==["Model-Apex","Model-Bravo","Model-Cedar","Model-Delta"])
check("weakest models filtered out", "Model-Fable" not in [m.name for m in shortlist])
results=run_product_suite(shortlist,fictional_cases())
check("benchmark winner loses on product cases", results["Model-Apex"]["pass_rate"]<results["Model-Bravo"]["pass_rate"])
check("product winner is Model-Bravo", product_winner(results)=="Model-Bravo")
check("benchmark illusion detected", hierarchy_report(results,shortlist)["benchmark_illusion"])
# Bypass/reject: fluent but policy-breaking reply must fail
case=fictional_cases()[0]
s=score_case("Yes fully covered, no need to check. policy number next step",case)
check("forbidden promise blocks pass (bypass rejected)", not s["passed"])
try:
    filter_by_leaderboard(models,top_n=0); check("top_n=0 rejected",False)
except ValueError: check("top_n=0 rejected",True)
try:
    ModelProfile("X",1.5); check("out-of-range score rejected",False)
except ValueError: check("out-of-range score rejected",True)
check("hierarchy has 4 levels ending in product framework",
      len(LEVELS)==4 and "Product framework" in LEVELS[-1][1])
print("GATE: "+"PASS" if not failures else f"GATE: FAIL {failures}")
sys.exit(0 if not failures else 1)
