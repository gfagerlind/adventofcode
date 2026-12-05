import sys
from functools import lru_cache, partial
import re


@lru_cache
def append(x, a):
    return str(x) + str(a)


@lru_cache
def mult(x, a):
    return str(x * a)


@lru_cache
def div(x, a):
    return str(x // a)


@lru_cache
def rep(x, a, b):
    return str(x).replace(str(a), str(b))


@lru_cache
def oct2(x):
    return oct(x)[2:]


@lru_cache
def bksp(x):
    if len(str(x)) > 1:
        return str(x)[:-1]
    return str(x)


with open(sys.argv[1]) as f:
    rules = set()
    output = set([0])
    reg = re.compile("\\d+")
    for r in f.read().strip().split(" "):
        nums = list(map(int,reg.findall(r)))
        if "*" in r:
            rules.add(partial(mult, a=nums[0]))
            continue
        if "/" in r:
            rules.add(partial(div, a=nums[0]))
            continue
        if "oct" in r:
            rules.add(oct2)
            continue
        if "bksp" in r:
            rules.add(bksp)
            continue
        if "->" in r:
            rules.add(partial(rep, a=nums[0], b=nums[1]))
            continue
        rules.add(partial(append, a=nums[0]))
    for i in range(3):
        newoutput = set()
        for rule in rules:
            for o in output:
                res = rule(o)
                if len(res) < 5:
                    newoutput.add(int(res))
        output |= newoutput
    print(sum(output))
    oldlength = 0
    while oldlength != len(output):
        oldlength = len(output)
        newoutput = set()
        for rule in rules:
            for o in output:
                res = rule(o)
                if len(res) < 5:
                    newoutput.add(int(res))
        output |= newoutput
    print(sum(output))
