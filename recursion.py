"""
Script: recursion.py
IS 211 Week 13 Assignment - Recursive Algorithms.
"""


def fibonnaci(n):
    """Return the nth element of the Fibonacci sequence (1, 1, 2, 3, 5, ...)."""
    if n <= 0:
        raise ValueError("n must be a positive integer (1 or greater).")
    if n == 1 or n == 2:
        return 1
    return fibonnaci(n - 1) + fibonnaci(n - 2)


def gcd(a, b):
    """Return the greatest common divisor of integers a and b using Euclid's algorithm."""
    a = abs(a)
    b = abs(b)
    if b == 0:
        return a
    return gcd(b, a % b)


def compareTo(s1, s2):
    """
    Recursively compare two strings:
    - returns a negative integer if s1 < s2
    - returns 0 if s1 == s2
    - returns a positive integer if s1 > s2
    """
    if s1 == "" and s2 == "":
        return 0
    if s1 == "":
        return -ord(s2[0])
    if s2 == "":
        return ord(s1[0])
    if s1[0] != s2[0]:
        return ord(s1[0]) - ord(s2[0])
    return compareTo(s1[1:], s2[1:])


if __name__ == "__main__":
    print("fibonnaci(6):", fibonnaci(6))          # 8
    print("gcd(48, 18):", gcd(48, 18))            # 6
    print("compareTo('abc', 'abd'):", compareTo("abc", "abd"))  # negative
    print("compareTo('abc', 'abc'):", compareTo("abc", "abc"))  # 0
    print("compareTo('abd', 'abc'):", compareTo("abd", "abc"))  # positive
