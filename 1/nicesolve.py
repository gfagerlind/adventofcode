#!/bin/python
import sys, math
from collections import Counter
with open(sys.argv[1]) as f:
    c = sorted(Counter(int(l) for l in f.readlines()).items(), key=lambda x: x[1])
    d = math.prod(x[0] for x in c[-3:])
    f = math.prod(x[0] for x in c[:3])
    print(d,f)
