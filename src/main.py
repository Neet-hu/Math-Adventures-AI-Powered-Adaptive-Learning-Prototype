from puzzle_generator import PuzzleGenerator
from tracker import PerformanceTracker
from adaptive_engine import AdaptiveEngine
import time

def main():
    print("\n🎉 Welcome to Math Adventures — Adaptive Learning Prototype!\n")

    # User info
    name = input("Enter your name: ")

    difficulty = input("Choose starting difficulty (easy/medium/hard): ").lower()
    if difficulty not in ["easy", "medium", "hard"]:
        difficulty = "easy"

    print(f"\nHi {name}! Let's begin your math adventure! 🚀\n")

    generator = PuzzleGenerator()
    tracker = PerformanceTracker()
    engine = AdaptiveEngine()

    rounds = 5  # small for demo

    for i in range(1, rounds + 1):
        print(f"\n--- Puzzle {i} ---")
        problem, answer = generator.generate(difficulty)

        print(f"Solve: {problem}")

        start = time.time()
        try:
            user_answer = float(input("Your answer: "))
        except:
            user_answer = None
        end = time.time()

        correct = (user_answer == answer)
        time_taken = round(end - start, 2)

        tracker.log(correct, time_taken, difficulty)

        if correct:
            print(f"✅ Correct! (Time: {time_taken}s)")
        else:
            print(f"❌ Incorrect. Correct answer was: {answer}")

        difficulty = engine.update_difficulty(tracker.get_recent_accuracy(), difficulty)
        print(f"Next difficulty → {difficulty.upper()}")

    # Summary
    print("\n===== SESSION SUMMARY =====")
    summary = tracker.get_summary()

    print(f"👦 Learner: {name}")
    print(f"🎯 Accuracy: {summary['accuracy']}%")
    print(f"⏱ Avg Time: {summary['avg_time']} sec")
    print(f"📈 Difficulty Trend: {summary['difficulty_trend']}")
    print(f"⭐ Recommended Next Level: {engine.recommend_level(summary['accuracy'])}")
    print("===========================\n")

if __name__ == "__main__":
    main()
