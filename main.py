"""Tiny LIS: patience-sorting tails with bisect, O(n log n) per case."""
import sys, os, glob
from bisect import bisect_left


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        n = nums[i]
        i += 1
        a = nums[i:i + n]
        i += n
        tails = []
        for x in a:
            j = bisect_left(tails, x)
            if j == len(tails):
                tails.append(x)
            else:
                tails[j] = x
        out.append(str(len(tails)))
    return "\n".join(out) + "\n"


def main():
    ins = sorted(glob.glob("/input/*.in"))
    if ins:
        os.makedirs("/output", exist_ok=True)
        for p in ins:
            o = "/output/" + os.path.basename(p)[:-3] + ".out"
            with open(p) as f:
                result = solve(f.read())
            with open(o, "w") as f:
                f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
