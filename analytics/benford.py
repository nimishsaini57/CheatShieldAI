import math
from collections import Counter

BENFORD_DIST = {
    1: 0.301, 2: 0.176, 3: 0.125, 4: 0.097,
    5: 0.079, 6: 0.067, 7: 0.058, 8: 0.051, 9: 0.046
}

def benford_score(numbers):
    """
    numbers: list of numeric answers
    returns deviation score
    """

    first_digits = []
    for n in numbers:
        n = abs(int(n))
        if n > 0:
            first_digits.append(int(str(n)[0]))

    if len(first_digits) < 5:
        return 0   # not enough data

    freq = Counter(first_digits)
    deviation = 0

    for d, expected in BENFORD_DIST.items():
        observed = freq.get(d, 0) / len(first_digits)
        deviation += abs(observed - expected)

    return round(deviation, 3)
