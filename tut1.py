import sys

def main() -> None:
     
    if(len(sys.argv) == 1):
        print("*crickets*")

    elif(len(sys.argv) == 2):
        print(sys.argv[1] + " is arguing with himself")
   

    elif(len(sys.argv) >= 3):
        print("much hilarity ensues")


    else:
        print(sys.argv[1] + " is having an argument with " + sys.argv[2])
if __name__ == "__main__":
     main()


