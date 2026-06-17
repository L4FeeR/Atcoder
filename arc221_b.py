import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    N = int(data[0])
    P = int(data[1])
    
    # Calculate the number of possible sequences mod P
    # To be fully implemented
    ans = 0
    print(ans % P)

def main():
    solve()

if __name__ == '__main__':
    main()