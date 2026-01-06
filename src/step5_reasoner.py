from typing import List, Dict

def reason_over_evidence(
    claim: Dict,
    evidence_chunks: List[str]
) -> Dict:
    """
    Decide whether evidence SUPPORTS or CONTRADICTS the claim.
    Returns decision + explanation.
    """

    support_score = 0
    contradict_score = 0

    for chunk in evidence_chunks:
        text = chunk.lower()

        # -----------------------------
        # Case: Navigation disorientation claim
        # -----------------------------
        if claim["effect"] == "disorientation" and claim["domain"] == "navigation":

            # SUPPORT indicators
            if any(word in text for word in [
                "confused", "mistake", "wrong direction", "miscalculated"
            ]):
                support_score += 1

            # CONTRADICTION indicators
            if any(word in text for word in [
                "accurately", "correctly", "precise", "expert navigator"
            ]):
                contradict_score += 1

        # -----------------------------
        # Language skill claim
        # -----------------------------
        if claim["domain"] == "linguistics":

            if any(word in text for word in [
                "translated", "spoke fluently", "understood"
            ]):
                support_score += 1

            if "could not understand" in text:
                contradict_score += 1

    # -----------------------------
    # FINAL DECISION LOGIC
    # -----------------------------
    if contradict_score > support_score:
        decision = 0
        explanation = "Evidence contradicts the backstory claim."
    else:
        decision = 1
        explanation = "Evidence supports or does not contradict the claim."

    return {
        "decision": decision,
        "support_score": support_score,
        "contradict_score": contradict_score,
        "explanation": explanation
    }
