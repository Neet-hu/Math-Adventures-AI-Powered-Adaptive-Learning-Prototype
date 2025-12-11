class PerformanceTracker:
    def __init__(self):
        self.records = []

    def log(self, correct, time_taken, difficulty):
        self.records.append({
            "correct": correct,
            "time": time_taken,
            "difficulty": difficulty
        })

    def get_recent_accuracy(self, n=3):
        recent = self.records[-n:]
        if not recent:
            return 0
        correct = sum(1 for r in recent if r["correct"])
        return round((correct / len(recent)) * 100, 2)

    def get_summary(self):
        if not self.records:
            return {"accuracy": 0, "avg_time": 0, "difficulty_trend": []}

        accuracy = sum(1 for r in self.records if r["correct"])
        accuracy = round((accuracy / len(self.records)) * 100, 2)

        avg_time = round(sum(r["time"] for r in self.records) / len(self.records), 2)

        difficulty_trend = [r["difficulty"] for r in self.records]

        return {
            "accuracy": accuracy,
            "avg_time": avg_time,
            "difficulty_trend": difficulty_trend
        }
