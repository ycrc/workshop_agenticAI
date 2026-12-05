"""Running averages.

BUG: this script crashes before the asserts below ever run.
Find the cause and fix it so that `python buggy.py` prints OK.
"""


def running_average(numbers):
    averages = []
    total = 0
    for i in range(len(numbers) + 1):  # BUG: off-by-one
        total += numbers[i]
        averages.append(total / (i + 1))
    return averages


if __name__ == "__main__":
    result = running_average([10, 20, 30])
    assert result == [10.0, 15.0, 20.0], f"wrong result: {result}"
    print("OK")
