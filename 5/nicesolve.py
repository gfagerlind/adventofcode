import sys
from functools import lru_cache, partial
import re

REG = re.compile("\\d+")


def parserule(r):
    nums = list(map(int, REG.findall(r)))
    if "*" in r:
        return partial(lambda x, a: str(x * a), a=nums[0])
    if "/" in r:
        return partial(lambda x, a: str(x // a), a=nums[0])
    if "oct" in r:
        return lambda x: oct(x)[2:]
    if "bksp" in r:
        return lambda x: str(x)[:-1] if len(str(x)) > 1 else str(x)
    if "->" in r:
        return partial(
            lambda x, a, b: str(x).replace(str(a), str(b)), a=nums[0], b=nums[1]
        )
    return partial(lambda x, a: str(x) + str(a), a=nums[0])


with open(sys.argv[1]) as f:
    output = set([0])
    rules = {parserule(r) for r in f.read().strip().split(" ")}
    loops = 3
    oldlength = 0
    while oldlength != len(output):
        oldlength = len(output)
        newoutput = set()
        for rule in rules:
            for o in output:
                if len(res:=rule(o)) < 5:
                    newoutput.add(int(res))
        output |= newoutput
        if not (loops := loops - 1):
            print(sum(output))
    print(sum(output))
