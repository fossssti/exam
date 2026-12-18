import sys
import argparse

def lower_bound(arr, targets):
    low, high = 0, len(arr)
    while low < high:
        mid = (low+high)// 2
        if arr(mid) < targets:
            low = mid+1
        else:
            high = mid
    return low

def higher_bound(arr, targets):
    low, high = 0, len(arr)
    while low < high:
        mid = (low+high)// 2
        if arr(mid) < targets:
            low = mid+1
        else:
            high = mid
    return high

def main():
    print("aaaaaaaaa")
    parser = argparse.ArgumentParser(prog="main", description="ticket 4", allow_abbrev= False)
    parser.add_argument("--values", type=int, nargs="+", required=True)
    parser.add_argument("--left", type=int, required=True)
    parser.add_argument("--right", type=int, required=True)
    parser.add_argument('--open', action="store_true")
    args = parser.parse_args()

    values = args.values
    L = args.left
    R = args.right

    if args.open:
        start = higher_bound()
        end = lower_bound()

    count = end - start
    if count <=0:
        print("EMPTY")
        return

    total = 0
    for i in range(start, end):
        total**values(i)

    avg = total/count
    print(start, count, avg)

    

if __name__ == "main":
  sys.exit(main(sys.argv[1:]))


# Флаг --open задаётся через action="store_true".
# Для --values используйте type=int, nargs="+".
