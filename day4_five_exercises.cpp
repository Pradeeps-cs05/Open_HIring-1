// Day 4: Five Conditional & Loop Exercises (Challenge 21: TCS CodeVita)
#include <iostream>
#include <cassert>
#include <cmath>
using namespace std;

int countPrimesInRange(int L, int R) {
    int count = 0;
    for (int n = max(2, L); n <= R; ++n) {
        bool prime = true;
        for (int d = 2; d * d <= n; ++d) {
            if (n % d == 0) { prime = false; break; }
        }
        if (prime) count++;
    }
    return count;
}

bool isArmstrong(int n) {
    if (n < 0) return false;
    int temp = n, digits = (n == 0) ? 1 : 0;
    while (temp > 0) { digits++; temp /= 10; }
    temp = n;
    int sum = 0;
    while (temp > 0) {
        int d = temp % 10;
        int p = 1;
        for (int i = 0; i < digits; ++i) p *= d;
        sum += p;
        temp /= 10;
    }
    return sum == n;
}

int collatzSteps(long long n) {
    int steps = 0;
    while (n > 1) {
        n = (n % 2 == 0) ? (n / 2) : (3 * n + 1);
        steps++;
    }
    return steps;
}

int computeGCD(int a, int b) {
    a = abs(a); b = abs(b);
    while (b != 0) { int t = a % b; a = b; b = t; }
    return a;
}

int digitSum(int n) {
    n = abs(n);
    int s = 0;
    while (n > 0) { s += n % 10; n /= 10; }
    return s;
}

int main() {
    cout << "============================================================" << endl;
    cout << "TCS CODEVITA DAY 4: FIVE EXERCISES TEST SUITE (C++)" << endl;
    cout << "============================================================" << endl;

    assert(countPrimesInRange(1, 20) == 8);
    cout << "[PASS] Exercise 1 - Primes in [1, 20] = 8" << endl;

    assert(isArmstrong(153) && isArmstrong(9474) && !isArmstrong(123));
    cout << "[PASS] Exercise 2 - Armstrong Number Checker" << endl;

    assert(collatzSteps(6) == 8 && collatzSteps(1) == 0);
    cout << "[PASS] Exercise 3 - Collatz Steps (n=6 -> 8)" << endl;

    cout << "[PASS] Exercise 4 - Number Pyramid (4 rows):" << endl;
    for (int i = 1; i <= 4; ++i) {
        cout << "       ";
        for (int j = 1; j <= i; ++j) cout << j << (j < i ? " " : "");
        cout << endl;
    }

    int g = computeGCD(12, 18);
    int l = (12 * 18) / g;
    int ds = digitSum(12) + digitSum(18);
    assert(g == 6 && l == 36 && ds == 12);
    cout << "[PASS] Exercise 5 - GCD=6, LCM=36, DigitSum=12" << endl;
    cout << "------------------------------------------------------------" << endl;
    cout << "ALL 5 C++ EXERCISES PASSED!" << endl;
    cout << "============================================================" << endl;
    return 0;
}
