import stdio  # type: ignore
import math
import stdarray
import sys
import random


def main() -> None:

    common = 0
    sets = 0

    coups = int(sys.argv[1])
    first = 0

    coupons = stdarray.create1D(len(sys.argv) - 2, 0)

    K = stdarray.create1D(coups, 0)

    for m in range(coups):
        K[m] = m

    for a in range(len(sys.argv) - 2):
        coupons[a] = int(sys.argv[a + 2])

    for c in range(len(K)):
        count = 0
        for d in range(len(coupons)):
            if K[c] == coupons[d]:
                count += 1
            if count == 2 and K[c] != 0 and first == 0:
                first = d
        if count >= 2:
            sets += count // 2

        K[c] = count
        if count > common:
            common = count
            com_coup = c

    stdio.writeln("Number of sets collected: " + str(sets))

    stdio.writeln("First set found after " + str(first) + " coupons")

    stdio.writeln(
        "Type with most coupons is type "
        + str(com_coup)
        + " with "
        + str(common)
        + " coupons"
    )

    stdio.writeln("Number of each type")

    for i in range(len(K)):
        stdio.writeln(str(i) + ": " + str(K[i]))


if __name__ == "__main__":
    main()
