"""
Day 4: Five Conditional & Loop Competitive Programming Exercises
Challenge 21: TCS CodeVita - Domain 2
"""


# Exercise 1: Count Primes in Range [L, R]
def count_primes_in_range(left: int, right: int) -> int:
    count = 0
    for num in range(max(2, left), right + 1):
        is_p = True
        for d in range(2, int(num ** 0.5) + 1):
            if num % d == 0:
                is_p = False
                break
        if is_p:
            count += 1
    return count


# Exercise 2: Armstrong Number Checker
def is_armstrong(n: int) -> bool:
    if n < 0:
        return False
    digits = [int(ch) for ch in str(n)]
    power = len(digits)
    return sum(d ** power for d in digits) == n


# Exercise 3: Collatz Conjecture Steps to Reach 1
def collatz_steps(n: int) -> int:
    steps = 0
    while n > 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


# Exercise 4: Number Pyramid Pattern Generator
def number_pyramid(rows: int) -> list:
    pattern = []
    for i in range(1, rows + 1):
        line = " ".join(str(j) for j in range(1, i + 1))
        pattern.append(line)
    return pattern


# Exercise 5: GCD, LCM & Digit Sum Analyzer
def gcd_lcm_digit_sum(a: int, b: int) -> tuple:
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    gcd_val = x
    lcm_val = (abs(a * b) // gcd_val) if gcd_val != 0 else 0
    digit_sum = sum(int(d) for d in str(abs(a)) + str(abs(b)))
    return gcd_val, lcm_val, digit_sum


def run_tests():
    print("=" * 60)
    print("TCS CODEVITA DAY 4: FIVE CONDITIONAL & LOOP EXERCISES")
    print("=" * 60)

    assert count_primes_in_range(1, 20) == 8
    print("[PASS] Exercise 1 - Primes in [1, 20] = 8")

    assert is_armstrong(153) is True and is_armstrong(9474) is True and is_armstrong(123) is False
    print("[PASS] Exercise 2 - Armstrong Number Checker (153, 9474, 123)")

    assert collatz_steps(6) == 8 and collatz_steps(1) == 0
    print("[PASS] Exercise 3 - Collatz Steps (n=6 -> 8 steps)")

    pyr = number_pyramid(4)
    assert pyr == ["1", "1 2", "1 2 3", "1 2 3 4"]
    print("[PASS] Exercise 4 - Number Pyramid Generator (4 rows)")

    res = gcd_lcm_digit_sum(12, 18)
    assert res == (6, 36, 12)
    print(f"[PASS] Exercise 5 - GCD/LCM/DigitSum(12, 18) -> {res}")

    print("-" * 60)
    print("ALL 5 CODEVITA BASELINE EXERCISES PASSED!")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()
