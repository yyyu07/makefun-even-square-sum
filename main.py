"""Sum of squares of the even integers read from stdin.

Input: space-separated integers (extra whitespace / newlines tolerated,
negatives allowed, empty input yields 0).
Output: the sum as a single decimal number.
"""

import sys


def main() -> None:
    # Reading all bytes at once and splitting is the fastest simple
    # parse for hundreds of thousands of numbers; map(int, ...) avoids
    # a Python-level int() call per token in an explicit loop.
    # ``n & 1`` is 0 exactly for even n, including negative evens
    # (e.g. -2 & 1 == 0, -3 & 1 == 1), and 0 contributes 0.
    total = sum(
        n * n for n in map(int, sys.stdin.buffer.read().split()) if not n & 1
    )
    sys.stdout.write(str(total))


if __name__ == "__main__":
    main()
