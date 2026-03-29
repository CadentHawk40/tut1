import sys
import random

def main():
    N = int(sys.argv[1])
    verbose = len(sys.argv) > 2

    print(f"Running {N} simulations.")

    stay_wins = 0
    switch_wins = 0

    for _ in range(N):

        winning_door = random.randint(0, 2)

        first_pick = random.randint(0, 2)

        if first_pick == winning_door:
            if first_pick == 0:
                opened_door = random.choice([1, 2])
            elif first_pick == 1:
                opened_door = random.choice([0, 2])
            else:
                opened_door = random.choice([0, 1])
        else:
            for door in range(3):
                if door != first_pick and door != winning_door:
                    opened_door = door

        for door in range(3):
            if door != first_pick and door != opened_door:
                other_choice = door

        if first_pick == winning_door:
            stay_wins += 1
            result = "First pick wins!"
        else:
            switch_wins += 1
            result = "Other choice wins!"

        if verbose:
            print(f"winning_door={winning_door} "
                  f"first_pick={first_pick} "
                  f"opened_door={opened_door} "
                  f"other_choice={other_choice} "
                  f"{result}")

    print(f"Probability of win if stays:{stay_wins / N}")
    print(f"Probability of win if changes:{switch_wins / N}")


if __name__ == "__main__":
    main()
