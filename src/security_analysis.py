class SecurityAnalysis:
    """Evaluates the security of a sifted BB84 key."""

    def __init__(self, threshold: float = 0.11):
        self.threshold = threshold

    def evaluate(self, qber: float) -> dict:
        if not 0.0 <= qber <= 1.0:
            raise ValueError("QBER must be between 0 and 1.")

        return {
            "qber": qber,
            "threshold": self.threshold,
            "status": (
                "Potential eavesdropping detected"
                if qber > self.threshold
                else "No significant eavesdropping detected"
            ),
        }