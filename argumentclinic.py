import sys
import stdio

def main():
    num = len(sys.argv)
    if (num == 1): stdio.writeln("*crickets*")
    if (num == 2): stdio.writeln("Palin is arguing with themself.")
    if (num == 3): stdio.writeln("Palin is having an argument with Cleese.")
    if (num == 4): stdio.writeln("Much hilarity ensues.")
    if (num == 5): stdio.writeln("Much hilarity ensues.")

if __name__ == '__main__': main()
