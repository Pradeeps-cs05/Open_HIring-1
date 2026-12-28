"""
Day 3: Variables, Data Types & Standard I/O (CodeVita Style)
Challenge 21: TCS CodeVita - Domain 2
"""
import sys


def process_input(name: str, a: int, b: int, rate: float):
    print("=" * 52)
    print("TCS CODEVITA WEEK 1 - DAY 3 I/O & DATA TYPES")
    print("=" * 52)
    print(f"Participant : {name} ({type(name).__name__})")
    print(f"Integers    : a={a}, b={b} -> sum={a+b}, diff={a-b}, prod={a*b}")
    print(f"Division    : float={a/b:.3f}, floor={a//b}, mod={a%b}")
    print(f"Scaled Val  : {a * rate:.2f} ({type(rate).__name__})")
    print("=" * 52)


if __name__ == "__main__":
    if "--demo" in sys.argv:
        process_input("Pradeep S", 27, 4, 1.75)
    else:
        name = input("Enter Name [Pradeep S]: ").strip() or "Pradeep S"
        a = int(input("Enter Integer A [27]: ").strip() or "27")
        b = int(input("Enter Non-Zero Integer B [4]: ").strip() or "4")
        rate = float(input("Enter Float Multiplier [1.75]: ").strip() or "1.75")
        process_input(name, a, b, rate)
