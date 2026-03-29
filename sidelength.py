import math 
import sys


def main() -> None:
    a = float(sys.argv[1])
    b =float(sys.argv[2])

    side_length = math.sqrt(a**2 + b**2)

    print(side_length)

if __name__ == "__main__" :
    main()
