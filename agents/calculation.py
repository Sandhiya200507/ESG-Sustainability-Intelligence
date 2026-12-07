class CalculationAgent:

    def run(self, input_data):

        scores = input_data.get("scores", {})

        categories = [
            "environmental",
            "social",
            "governance"
        ]

        if not all(category in scores for category in categories):
            raise ValueError(
                "Environmental, social and governance scores are required"
            )

        for category in categories:
            score = scores[category]

            if (
                not isinstance(score, (int, float))
                or isinstance(score, bool)
                or not 0 <= score <= 100
            ):
                raise ValueError(
                    f"{category} score must be a number between 0 and 100"
                )

        weights = input_data.get("weights", {
            "environmental": 1/3,
            "social": 1/3,
            "governance": 1/3
        })

        if set(weights) != set(categories):
            raise ValueError("Weights must be provided for all ESG categories")

        if any(
            not isinstance(w, (int, float))
            or isinstance(w, bool)
            or w < 0
            for w in weights.values()
        ):
            raise ValueError("Weights must be non-negative numbers")

        if abs(sum(weights.values()) - 1.0) > 1e-6:
            raise ValueError("ESG weights must add up to 1")

        overall_score = sum(
            scores[category] * weights[category]
            for category in categories
        )

        overall_score = round(overall_score, 2)

        if overall_score >= 80:
            grade = "A"
            rating = "Excellent"
        elif overall_score >= 60:
            grade = "B"
            rating = "Good"
        elif overall_score >= 40:
            grade = "C"
            rating = "Average"
        else:
            grade = "D"
            rating = "Needs Improvement"

        return {
            "environmental_score": scores["environmental"],
            "social_score": scores["social"],
            "governance_score": scores["governance"],
            "overall_esg_score": overall_score,
            "grade": grade,
            "rating": rating,
            "weights": weights,
            "status": "completed"
        }