"""Finite controls for docs/trial-key.md. Uses only the standard library."""
from bisect import insort
from itertools import combinations, combinations_with_replacement, product


def check(condition, label):
    if not condition:
        raise SystemExit(f"Failed practice control {label}")


def find_zero(values):
    left, right = 0, len(values) - 1
    reads = 0
    while right - left > 1:
        mid = (left + right) // 2
        value = values[mid]
        reads += 1
        if value == 0:
            return mid, reads
        if value < 0:
            left = mid
        else:
            right = mid
    raise SystemExit("D reached adjacent endpoints of opposite signs")


def merge(values, repair):
    remaining = list(values)
    while len(remaining) > 1:
        if sorted(remaining[:2]) != sorted(remaining)[:2]:
            return False
        total = sum(remaining[:2])
        del remaining[:2]
        if repair:
            insort(remaining, total)
        else:
            remaining.insert(0, total)
    return remaining == [sum(values)]


def main():
    teams = [{1, 2}, {2, 3}, {1, 3}]
    check(all(a & b for a, b in combinations(teams, 2)) and not set.intersection(*teams), "A")

    pairs = [(i, 101 - i) for i in range(1, 51)]
    check(all(a + b == 101 for a, b in pairs), "B sums")
    check(sorted(x for pair in pairs for x in pair) == list(range(1, 101)), "B")

    # Two distinct heaviest items fit the same transcript of ten losses.
    comparisons = [(0, loser) for loser in range(1, 11)]
    for order in (list(range(12)), [11] + list(range(11))):
        check(all(order.index(a) < order.index(b) for a, b in comparisons), "C")

    arrays = 0
    for n in range(2, 9):
        for steps in product((-1, 0, 1), repeat=n):
            for start in range(1 - sum(steps), 0):
                values = [start]
                for step in steps:
                    values.append(values[-1] + step)
                index, reads = find_zero(values)
                check(values[index] == 0 and reads <= (n - 1).bit_length(), "D")
                arrays += 1
    check(arrays == 4633, "D coverage")

    individual = [{i} for i in range(7)]
    subsets = [{lamp for lamp in range(8) if lamp & (1 << bit)} for bit in range(3)]
    for tests in (individual, subsets):
        codes = {tuple(lamp in test for test in tests) for lamp in range(8)}
        check(len(codes) == 8, "E")

    check([4, 3, 4] != sorted([4, 3, 4]) and merge([2, 2, 3, 4], False), "F order")
    check(not merge([2, 2, 3, 3], False), "F pair")
    witness = [1, 1, 2, 2, 2]
    check(sum(witness[:2]) <= witness[2] and not merge(witness, False), "G guard")
    lists = 0
    for length in range(1, 9):
        for values in combinations_with_replacement(range(1, 6), length):
            check(merge(values, True), f"G repair on {values}")
            lists += 1
    check(lists == 1286, "G coverage")
    print(f"Practice controls A-G passed, including {arrays} arrays and {lists} sorted lists.")


if __name__ == "__main__":
    main()
