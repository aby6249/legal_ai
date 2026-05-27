from app.services.ai_explainer import generate_risk_explanation


def score_clause_risk(clause):

    content = clause["content"].lower()

    risk_level = "LOW"
    risk_score = 2
    reason = "Standard clause"



    if "unlimited liability" in content:

        risk_level = "HIGH"
        risk_score = 9

        reason = (
            "Unlimited liability detected. "
            "Firm policy requires liability cap at 2x."
        )



    elif (
        "non solicitation" in content
        or "non-solicitation" in content
    ):

        if "24 months" in content or "18 months" in content:

            risk_level = "HIGH"
            risk_score = 8

            reason = (
                "Non-solicitation exceeds "
                "firm policy maximum of 12 months."
            )



    elif "arbitration" in content:

        risk_level = "MEDIUM"
        risk_score = 5

        reason = (
            "Arbitration clause detected."
        )

    return {
        "clause_number": clause["clause_number"],
        "title": clause["title"],
        "risk_level": risk_level,
        "risk_score": risk_score,
        "reason": reason,
        "ai_explanation": generate_risk_explanation(
            clause["content"]
        )
    }