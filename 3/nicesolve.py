import sys


def check_corner(c1, c2, c_set):
    xs = (c1[0] + c2[0]) / 2
    ys = (c1[1] + c2[1]) / 2
    xd = (c2[0] - c1[0]) / 2
    yd = (c2[1] - c1[1]) / 2
    if 0 <= xd and 0 < yd and {
        (xs + yd, ys - xd),
        (xs - yd, ys + xd),
    }.issubset(c_set):
        return 1 if xd == yd else 0, 1
    return 0, 0


with open(sys.argv[1]) as f:
    l = f.readlines()
    c_list = [(x, y) for x in range(len(l)) for y in range(len(l[x])) if l[x][y] == "#"]
    c_set = set(c_list)
    print(
        tuple(
            map(
                sum,
                zip(
                    *[
                        check_corner(c1, c2, c_set)
                        for i, c1 in enumerate(c_list)
                        for c2 in c_list[i + 1 :]
                    ]
                ),
            )
        )
    )
