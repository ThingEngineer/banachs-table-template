"""Synthetic checker calibration. The reference is direct finite enumeration."""
from itertools import product
from math import comb

def reference(n, k):
    return sum(sum(bits) == k for bits in product((0, 1), repeat=n))

def missing_empty_case(n, k):
    return 0 if k == 0 else comb(n, k)

def first_mismatch(candidate):
    for n in range(7):
        for k in range(n + 1):
            expected = reference(n, k)
            actual = candidate(n, k)
            if actual != expected:
                return n, k, expected, actual
    return None

if first_mismatch(comb) is not None:
    raise SystemExit("Known counting identity failed.")
if first_mismatch(missing_empty_case) != (0, 0, 1, 0):
    raise SystemExit("The checker missed the seeded boundary fault or found a different first witness.")
print("Accepted the known identity on 28 cases; rejected its false variant at n=0, k=0.")
