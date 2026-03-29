import sys
import random 

def main() :

    sim_num = int(sys.argv[1])
    number = [ 2, 3, 4 ,5 ,6 ,7 ,8 ,9 , 10, "Ace", "King", "Queen", "Jack"]
    suit = [ "spade", "clubs" , "hearts" , "diamonds"]

    for _ in range(sim_num) :
        for _ in range(5) :

            number_num = random.randint(0,12)
            number_suit = random.randint(0,3)

            print(str(number[number_num]) + " of " + str(suit[number_suit]))
        
        print("\n")
if __name__ == "__main__":
    main()



