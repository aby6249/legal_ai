def calculate_risk_delta(status, old_content, new_content):

    old_text = old_content.lower()
    new_text = new_content.lower()

    # Liability reducing
    if (
        "unlimited liability" in old_text
        and "2x" in new_text
    ):

        return "RISK DECREASED"

    # NON solicitation added
    if (
        "24 months" in new_text
        or "18 months" in new_text
    ):

        return "RISK INCREASED"

    # Arbitration removed
    if (
        status == "REMOVED"
        and "arbitration" in old_text
    ):

        return "RISK INCREASED"

    return "NEUTRAL"