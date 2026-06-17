import random
from typing import Tuple


DIFFICULTY_LEVELS = ["Easy", "Medium", "Hard"]


class PuzzleGenerator:
    def __init__(self):
        pass

    def generate(self, difficulty: str) -> Tuple[str, float]:
        
        if difficulty == "Easy":
            return self._easy_puzzle()
        elif difficulty == "Medium":
            return self._medium_puzzle()
        elif difficulty == "Hard":
            return self._hard_puzzle()
        else:
           
            return self._easy_puzzle()

    def _easy_puzzle(self) -> Tuple[str, float]:
        
        a = random.randint(0, 10)
        b = random.randint(0, 10)
        op = random.choice(["+", "-"])
        if op == "+":
            ans = a + b
        else:
            ans = a - b
        question = f"{a} {op} {b} = ?"
        return question, ans

    def _medium_puzzle(self) -> Tuple[str, float]:
        
        op = random.choice(["+", "-", "*"])
        if op in ["+", "-"]:
            a = random.randint(10, 50)
            b = random.randint(1, 30)
            ans = a + b if op == "+" else a - b
        else:
            
            a = random.randint(2, 10)
            b = random.randint(2, 10)
            ans = a * b
        question = f"{a} {op} {b} = ?"
        return question, ans

    def _hard_puzzle(self) -> Tuple[str, float]:
       
        op = random.choice(["*", "/"])
        if op == "*":
            a = random.randint(5, 12)
            b = random.randint(5, 12)
            ans = a * b
        else:
            
            b = random.randint(2, 12)
            ans = random.randint(2, 12)
            a = b * ans
        question = f"{a} {op} {b} = ?"
        return question, float(ans)
