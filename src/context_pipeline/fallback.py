from typing import Dict


def should_trigger_fallback(confidence: float, unresolved_conflicts: int) -> bool:
    return confidence < 0.45 or unresolved_conflicts > 0


def build_fallback(query: str, reason: str) -> Dict[str, object]:
    return {
        "triggered": True,
        "reason": reason,
        "message": f"Need clarification before answering safely: {query[:80]}",
    }


def no_fallback() -> Dict[str, object]:
    return {"triggered": False, "reason": None, "message": None}
