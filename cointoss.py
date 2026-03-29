import sys
import random

def alice():
    tosses = 0
    prev = 0

    while True:
        tosses += 1
        coin = random.randint(1,2)

        if prev == 1 and coin == 1:
            return tosses

        prev = coin


def bob():
    tosses = 0
    prev = 0

    while True:
        tosses += 1
        coin = random.randint(1,2)

        if prev == 1 and coin == 2:
            return tosses

        prev = coin


def main():
    sim_num = int(sys.argv[1])
    print("Running", sim_num, "simulations.")

    alice_wins = 0

    for _ in range(sim_num):
        a = alice()
        b = bob()

        if a < b:
            alice_wins += 1

    print(alice_wins / sim_num)


if __name__ == "__main__":
    main()



        



            





