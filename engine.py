from collections import defaultdict
from rules import RULES
from knowledge_base import DISORDER_INFO, RECOMMENDATIONS, PRIORITY


def combine_certainty_factor(current_cf, new_cf):
    """
    Certainty factor combination formula for positive evidence:
    CFcombined = CF1 + CF2 * (1 - CF1)
    """
    return current_cf + new_cf * (1 - current_cf)


def get_severity(score_percent):
    if score_percent >= 70:
        return "High"
    elif score_percent >= 40:
        return "Moderate"
    elif score_percent >= 20:
        return "Low"
    return "Very Low"


def analyze_sleep_disorder(facts):
    disorders = set(rule["disorder"] for rule in RULES)

    scores = {disorder: 0.0 for disorder in disorders}
    fired_rules = defaultdict(list)

    for rule in RULES:
        try:
            matched = rule["condition"](facts)
        except Exception:
            matched = False

        if matched:
            disorder = rule["disorder"]
            old_score = scores[disorder]
            new_score = combine_certainty_factor(old_score, rule["cf"])
            scores[disorder] = new_score

            fired_rules[disorder].append({
                "rule_id": rule["id"],
                "description": rule["description"],
                "cf": rule["cf"]
            })

    results = []

    for disorder, cf_score in scores.items():
        score_percent = round(cf_score * 100)
        results.append({
            "disorder": disorder,
            "score": score_percent,
            "severity": get_severity(score_percent),
            "priority": PRIORITY.get(disorder, 0),
            "matched_rules": len(fired_rules[disorder]),
            "info": DISORDER_INFO.get(disorder, ""),
            "recommendations": RECOMMENDATIONS.get(disorder, [])
        })

    # Conflict resolution strategy:
    # 1. Higher certainty score
    # 2. Higher medical priority
    # 3. More matched rules
    results.sort(
        key=lambda x: (x["score"], x["priority"], x["matched_rules"]),
        reverse=True
    )

    top_result = results[0]

    return {
        "top_result": top_result,
        "all_results": results,
        "fired_rules": dict(fired_rules),
        "total_rules": len(RULES),
        "total_fired_rules": sum(len(v) for v in fired_rules.values()),
        "conflict_resolution": [
            "Higher certainty factor score is preferred.",
            "If scores are close, medically serious disorders are prioritized.",
            "If still tied, result with more matched rules is preferred."
        ]
    }