import sys
import array
import math
import stdio  # type:ignore
import random


def main() -> None:
    sim_num = int(sys.argv[1])

    std.write("number of games:" + str(sim_num))

    suits = [Clubs, Spades, Dimonds, Hearts]

    Clbs = 0
    cleft = 13

    Spd = 0
    sleft = 13

    Dim = 0
    dleft = 13

    Hrts = 0
    hleft = 13

    for _ in range(sim_num):

        suits_left = 3

        for _ in range(4):
            deckfn = False
            cleft = 13

            sleft = 13

            dleft = 13

            hleft = 13

            curcard = ""

            i = 0

            while not deckfn:
                i += 1

                curcard = suits[random.randint(0, suits_left)]

                if curcard == Spades:
                    Spd += 1
                    sleft -= 1

                if curcard == Clubs:
                    CLbs += 1
                    cleft -= 1

                if curcard == Hearts:
                    Hrts += 1
                    hleft -= 1

                if curcard == Dimonds:
                    Dim += 1
                    dleft -= 1

                if dleft == 0:
                    suits_left -= 1
                    suits.remove("Dimonds")

                if hleft == 0:
                    suits_left -= 1
                    suits.remove("Hearts")

                if cleft == 0:
                    suits_left -= 1
                    suits.remove("Clubs")

                if sleft == 0:
                    suits_left -= 1
                    suits.remove("Spades")

                if i == 13:

                    deckfn = True
