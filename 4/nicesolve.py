import sys


def check_line(l):
    for i in range(1,len(l)+1):
        for j in range(len(l)):
            if len(set(l[j::i]) - set('?')) > 1:
                break
        else:
            return i


with open(sys.argv[1]) as f:
    lines = f.read().splitlines()
    print(sum(check_line(l) for l in lines))
    print(check_line("".join(lines)))
