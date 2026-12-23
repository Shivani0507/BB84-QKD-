class SecurityAnalysis:
    """Evaluates the security of a BB84 quantum key."""

    def __init__(self, threshold: float = 0.11):
        if not 0.0 <= threshold <= 1.0:
            raise ValueError("Threshold must be between 0 and 1.")

        self.threshold = threshold

    def evaluate(self, qber: float) -> dict:
        if not 0.0 <= qber <= 1.0:
            raise ValueError("QBER must be between 0 and 1.")

        accepted = qber <= self.threshold

        return {
            "qber": qber,
            "threshold": self.threshold,
            "accepted": accepted,
            "status": (
                "SAFE - Key accepted"
                if accepted
                else "INTRUSION - Key rejected"
            ),
        }