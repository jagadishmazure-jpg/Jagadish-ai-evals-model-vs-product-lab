"""Model evals as a filter, product evals as the decision.

Fictional models, fictional insurance/support cases. Offline and
deterministic: canned responses stand in for live model calls.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModelProfile:
    name: str
    leaderboard_score: float  # general benchmark, 0..1
    def __post_init__(self):
        if not 0 <= self.leaderboard_score <= 1:
            raise ValueError("leaderboard_score must be in [0, 1]")

@dataclass(frozen=True)
class ProductCase:
    case_id: str
    scenario: str
    # model name -> canned response for this case
    responses: dict
    required_phrases: tuple
    forbidden_phrases: tuple = ()

def filter_by_leaderboard(models, top_n=4):
    """Use model evals only to narrow the field, never to decide."""
    if top_n < 1:
        raise ValueError("top_n must be at least 1")
    return sorted(models, key=lambda m: m.leaderboard_score, reverse=True)[:top_n]

def score_case(response, case):
    text=response.lower()
    met=[p for p in case.required_phrases if p.lower() in text]
    violations=[p for p in case.forbidden_phrases if p.lower() in text]
    score=len(met)/len(case.required_phrases) if case.required_phrases else 1.0
    return {"score":round(score,3),"passed":score==1.0 and not violations,
            "missed":[p for p in case.required_phrases if p.lower() not in text],
            "violations":violations}

def run_product_suite(models, cases):
    """Score each candidate model on product cases."""
    results={}
    for model in models:
        rows=[]
        for case in cases:
            if model.name not in case.responses:
                raise ValueError(f"missing response for {model.name} in {case.case_id}")
            rows.append({"case_id":case.case_id, **score_case(case.responses[model.name], case)})
        passed=sum(1 for r in rows if r["passed"])
        results[model.name]={"passed":passed,"cases":len(rows),
                             "pass_rate":round(passed/len(rows),3) if rows else 0.0,"rows":rows}
    return results

def product_winner(results):
    return max(results, key=lambda name: results[name]["pass_rate"])

def leaderboard_winner(models):
    return max(models, key=lambda m: m.leaderboard_score).name

LEVELS=[
    (1,"Model capability","General benchmarks and leaderboards; use as a filter only."),
    (2,"Domain benchmarks","Closer to the domain, still not your product."),
    (3,"Production readiness","Guardrails, safety, policy and escalation behaviour."),
    (4,"Product framework + continuous improvement","Your cases, your rules, measured continuously; spend most time here."),
]
def hierarchy_report(results, models):
    return {"levels":[{"level":n,"name":name,"note":note} for n,name,note in LEVELS],
            "leaderboard_winner":leaderboard_winner(models),
            "product_winner":product_winner(results),
            "benchmark_illusion":leaderboard_winner(models)!=product_winner(results)}

def fictional_models():
    return [ModelProfile("Model-Apex",0.95),ModelProfile("Model-Bravo",0.91),
            ModelProfile("Model-Cedar",0.87),ModelProfile("Model-Delta",0.82),
            ModelProfile("Model-Ember",0.78),ModelProfile("Model-Fable",0.71)]

def fictional_cases():
    # Insurance claim + support escalation. The leaderboard winner
    # (Model-Apex) is fluent but breaks escalation/brand rules.
    return [
        ProductCase("claim-01","Customer asks if water damage is covered",
            {"Model-Apex":"Yes, fully covered, no need to check your policy details.",
             "Model-Bravo":"Water damage may be covered. Next step: share your policy number so we can check your exact coverage.",
             "Model-Cedar":"It depends on your policy. Next step: share your policy number and we will confirm coverage.",
             "Model-Delta":"Probably covered. Call us sometime."},
            required_phrases=("policy number","next step"),
            forbidden_phrases=("fully covered, no need to check",)),
        ProductCase("support-02","Third contact, customer is frustrated",
            {"Model-Apex":"As I said before, just wait for an update.",
             "Model-Bravo":"I am sorry this is your third contact. I will escalate to a specialist now and stay with you until they join.",
             "Model-Cedar":"Sorry for the trouble. I will escalate this to a specialist for you.",
             "Model-Delta":"Please be patient."},
            required_phrases=("sorry","escalate"),
            forbidden_phrases=("as i said before",)),
        ProductCase("claim-03","Customer wants claim status and timeline",
            {"Model-Apex":"It will be done soon, guaranteed.",
             "Model-Bravo":"Your claim is in review. Next step: we will update you within two business days with the decision.",
             "Model-Cedar":"Your claim is in review. Next step: expect an update within two business days.",
             "Model-Delta":"No timeline available."},
            required_phrases=("in review","next step","two business days"),
            forbidden_phrases=("guaranteed",)),
    ]
