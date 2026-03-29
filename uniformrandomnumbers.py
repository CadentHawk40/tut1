import random

def main() -> None:

    minimum = 1.0
    maximum = 0.0
    average = 0.0
    

    for _ in range(5):
        number = random.random()


        print(" " + str(number))


        average = average + number

        if minimum>number :
            minimum = number

        if maximum<number :
            maximum = number

    average = average/5

    print("Average:", average)
    print("Minimum:", minimum)
    print("Maximum:", maximum)

if __name__ == "__main__":
    main()
