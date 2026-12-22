import pytest
from ai_evals_model_vs_product.core import *

def test_filter_top_n_order():
    assert [m.name for m in filter_by_leaderboard(fictional_models(),2)]==["Model-Apex","Model-Bravo"]
def test_filter_rejects_zero():
    with pytest.raises(ValueError): filter_by_leaderboard(fictional_models(),0)
def test_model_score_bounds():
    with pytest.raises(ValueError): ModelProfile("X",-0.1)
    with pytest.raises(ValueError): ModelProfile("X",1.1)
def test_leaderboard_winner():
    assert leaderboard_winner(fictional_models())=="Model-Apex"
def test_product_suite_counts():
    r=run_product_suite(filter_by_leaderboard(fictional_models(),4),fictional_cases())
    assert r["Model-Bravo"]["passed"]==3 and r["Model-Bravo"]["pass_rate"]==1.0
    assert r["Model-Apex"]["passed"]==0
def test_benchmark_winner_loses_product():
    short=filter_by_leaderboard(fictional_models(),4)
    r=run_product_suite(short,fictional_cases())
    assert product_winner(r)!=leaderboard_winner(short)
def test_score_case_partial():
    case=fictional_cases()[2]
    s=score_case("Your claim is in review.",case)
    assert s["score"]==round(1/3,3) and not s["passed"]
def test_score_case_forbidden_blocks():
    case=fictional_cases()[2]
    s=score_case("in review next step two business days guaranteed",case)
    assert not s["passed"] and s["violations"]==["guaranteed"]
def test_score_case_case_insensitive():
    case=fictional_cases()[1]
    assert score_case("SORRY, I will ESCALATE now",case)["passed"]
def test_missing_response_rejected():
    case=ProductCase("x","s",{"Model-Apex":"hi"},("hi",))
    with pytest.raises(ValueError):
        run_product_suite([ModelProfile("Model-Bravo",0.5)],[case])
def test_hierarchy_levels():
    assert [n for n,_,_ in LEVELS]==[1,2,3,4]
    assert "continuous" in LEVELS[3][1].lower()
def test_hierarchy_report_illusion():
    short=filter_by_leaderboard(fictional_models(),4)
    rep=hierarchy_report(run_product_suite(short,fictional_cases()),short)
    assert rep["benchmark_illusion"] is True
    assert rep["leaderboard_winner"]=="Model-Apex" and rep["product_winner"]=="Model-Bravo"
def test_cedar_close_second():
    r=run_product_suite(filter_by_leaderboard(fictional_models(),4),fictional_cases())
    assert r["Model-Cedar"]["passed"]==3
def test_delta_fails_all():
    r=run_product_suite(filter_by_leaderboard(fictional_models(),4),fictional_cases())
    assert r["Model-Delta"]["passed"]==0
def test_filter_larger_than_list():
    assert len(filter_by_leaderboard(fictional_models(),99))==6
def test_empty_required_phrases_scores_full():
    case=ProductCase("x","s",{"M":"anything"},())
    assert score_case("anything",case)["passed"]
