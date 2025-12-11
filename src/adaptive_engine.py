class AdaptiveEngine:

    def update_difficulty(self, accuracy, current_level):
        # Rule-based evaluation
        if accuracy >= 80:
            return self.increase(current_level)
        elif accuracy <= 40:
            return self.decrease(current_level)
        return current_level

    def increase(self, level):
        if level == "easy":
            return "medium"
        if level == "medium":
            return "hard"
        return "hard"

    def decrease(self, level):
        if level == "hard":
            return "medium"
        if level == "medium":
            return "easy"
        return "easy"

    def recommend_level(self, accuracy):
        if accuracy >= 80:
            return "Hard"
        elif accuracy >= 50:
            return "Medium"
        else:
            return "Easy"
