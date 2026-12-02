import sys
from collections import Counter

order = "roygbv"

with open(sys.argv[1]) as f:
    data = f.readlines()[0][0:-1]
    p = [0] + list(map(order.index, data))
    print(6 * sum(1 for d in [j - i for i, j in zip(p[:-1], p[1:])] if d <= 0) + p[-1])
    count = Counter(data)
    # only works if all colors are present
    print(1 + sum(6 * (count[k] - 1) + 5 for k in order))
