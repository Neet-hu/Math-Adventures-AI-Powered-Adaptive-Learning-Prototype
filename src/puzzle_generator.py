import random

class PuzzleGenerator:

    def generate(self, difficulty):
        if difficulty == "easy":
            return self.easy_problem()
        elif difficulty == "medium":
            return self.medium_problem()
        else:
            return self.hard_problem()

    def easy_problem(self):
        a, b = random.randint(1, 10), random.randint(1, 10)
        op = random.choice(["+", "-"])
        problem = f"{a} {op} {b}"
        answer = eval(problem)
        return problem, answer

    def medium_problem(self):
        a, b = random.randint(5, 20), random.randint(2, 10)
        op = random.choice(["+", "-", "*"])
        problem = f"{a} {op} {b}"
        answer = eval(problem)
        return problem, answer

    def hard_problem(self):
        a, b = random.randint(10, 50), random.randint(1, 10)
        op = random.choice(["+", "-", "*", "/"])
        if op == "/":
            b = random.randint(1, 10)  # ensure clean division
            a = b * random.randint(2, 10)
        problem = f"{a} {op} {b}"
        answer = round(eval(problem), 2)
        return problem, answer
