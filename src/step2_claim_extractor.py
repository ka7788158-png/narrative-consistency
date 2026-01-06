import re

def extract_claim(backstory: str) -> dict:
    """
    Converts raw backstory text into a structured claim.
    Rule-based (baseline).
    """

    text = backstory.lower()

    claim = {
        "event": None,
        "effect": None,
        "domain": None
    }

    # -----------------------------
    # Cognitive / memory issues
    # -----------------------------
    if "struck on the head" in text or "hit on the head" in text:
        claim["event"] = "head_injury"

        if "mixed up" in text or "confused" in text:
            claim["effect"] = "disorientation"
            claim["domain"] = "navigation"

    # -----------------------------
    # Language learning
    # -----------------------------
    elif "learned" in text or "picked up" in text:
        claim["event"] = "language_exposure"
        claim["effect"] = "language_skill"
        claim["domain"] = "linguistics"

    # -----------------------------
    # Trauma / loss
    # -----------------------------
    elif "died" in text or "watched" in text:
        claim["event"] = "trauma"
        claim["effect"] = "behavior_change"
        claim["domain"] = "psychology"

    # -----------------------------
    # Obsession / passion
    # -----------------------------
    elif "fell in love with" in text or "obsessed" in text:
        claim["event"] = "early_interest"
        claim["effect"] = "lifelong_passion"
        claim["domain"] = "personality"

    else:
        claim["event"] = "unknown"
        claim["effect"] = "unknown"
        claim["domain"] = "unknown"

    return claim


# -----------------------------
# TEST
# -----------------------------
if __name__ == "__main__":
    sample = (
        "During an Algerian geological survey he was struck on the head "
        "and afterwards often mixed up dates and directions."
    )

    extracted = extract_claim(sample)
    print(extracted)
