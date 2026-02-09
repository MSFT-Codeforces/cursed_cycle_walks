
def make_case(t, tests):
    # tests: list of dicts with keys n, p(list), s(str), L(list)
    out = [str(t)]
    for tc in tests:
        n = tc["n"]
        p = tc["p"]
        s = tc["s"]
        L = tc["L"]

        assert len(p) == n and sorted(p) == list(range(1, n + 1))
        assert len(s) == n and set(s) <= {"0", "1"}
        assert len(L) == n and all(isinstance(x, int) and x >= 0 for x in L)

        out.append(str(n))
        out.append(" ".join(map(str, p)))
        out.append(s)
        out.append(" ".join(map(str, L)))
    return "\n".join(out)


BIG = 10**18
cases = []

# Input 1: n=1, safe, L=0 (L_i=0 special case)
cases.append(make_case(1, [{
    "n": 1,
    "p": [1],
    "s": "1",
    "L": [0],
}]))

# Input 2: n=1, cursed, very large L (repetition + big L)
cases.append(make_case(1, [{
    "n": 1,
    "p": [1],
    "s": "0",
    "L": [BIG],
}]))

# Input 3: n=2, single 2-cycle, alternating s, L hits remainder behavior
cases.append(make_case(1, [{
    "n": 2,
    "p": [2, 1],
    "s": "01",
    "L": [1, 3],  # 3 = 2 + 1
}]))

# Input 4: n=2, all fixed points (cycles of length 1), all cursed, includes L=0
cases.append(make_case(1, [{
    "n": 2,
    "p": [1, 2],
    "s": "00",
    "L": [0, 5],
}]))

# Input 5: n=3, single 3-cycle, all safe => all answers must be 0 regardless of L
cases.append(make_case(1, [{
    "n": 3,
    "p": [2, 3, 1],
    "s": "111",
    "L": [0, 1, BIG],
}]))

# Input 6: n=3, single 3-cycle, all cursed => answer should be exactly L (wrap boundaries)
cases.append(make_case(1, [{
    "n": 3,
    "p": [2, 3, 1],
    "s": "000",
    "L": [2, 3, 4],  # k-1, k, k+1
}]))

# Input 7: n=4, two 2-cycles, mixed s, L includes multiples of cycle length
cases.append(make_case(1, [{
    "n": 4,
    "p": [2, 1, 4, 3],
    "s": "0101",
    "L": [2, 1, 4, 3],  # multiples and non-multiples of 2
}]))

# Input 8: n=5, single long cycle, alternating s, L around k and 2k
cases.append(make_case(1, [{
    "n": 5,
    "p": [2, 3, 4, 5, 1],
    "s": "01010",
    "L": [4, 5, 6, 9, 10],  # k-1, k, k+1, 2k-1, 2k
}]))

# Input 9: n=6, mixed cycle lengths (1,2,3), skewed s, includes huge L
cases.append(make_case(1, [{
    "n": 6,
    "p": [1, 3, 2, 5, 6, 4],  # (1)(2 3)(4 5 6)
    "s": "000111",
    "L": [7, 0, 1, 3, 4, BIG],
}]))

# Input 10: n=7, single long cycle, single cursed vertex, L hits k, k+1, 2k, 2k+1
cases.append(make_case(1, [{
    "n": 7,
    "p": [2, 3, 4, 5, 6, 7, 1],
    "s": "1110111",  # only vertex 4 cursed
    "L": [1, 2, 3, 7, 8, 14, 15],
}]))

# Input 11: n=8, single long cycle, half cursed then half safe, various L including 0 and BIG
cases.append(make_case(1, [{
    "n": 8,
    "p": [2, 3, 4, 5, 6, 7, 8, 1],
    "s": "00001111",
    "L": [0, 1, 7, 8, 9, 16, 17, BIG],
}]))

# Input 12: n=9, multiple cycles, all safe (all outputs 0), includes BIG
cases.append(make_case(1, [{
    "n": 9,
    "p": [2, 3, 4, 1, 5, 7, 6, 9, 8],  # (1 2 3 4)(5)(6 7)(8 9)
    "s": "111111111",
    "L": [0, 1, 2, 3, 4, 5, 6, 7, BIG],
}]))

# Input 13: n=10, varied cycles, random s, L crafted to include exact multiples and BIG
cases.append(make_case(1, [{
    "n": 10,
    "p": [2, 1, 4, 5, 3, 7, 6, 9, 10, 8],  # (1 2)(3 4 5)(6 7)(8 9 10)
    "s": "0100111010",
    "L": [2, 3, 3, 4, 6, 0, 1, BIG, 5, 2],
}]))

# Input 14: multi-test input (t>1) with tiny n to stress per-test reinit and I/O patterns
cases.append(make_case(5, [
    {"n": 1, "p": [1], "s": "0", "L": [0]},
    {"n": 2, "p": [2, 1], "s": "10", "L": [2, 0]},
    {"n": 3, "p": [1, 2, 3], "s": "101", "L": [1, 2, 3]},
    {"n": 4, "p": [2, 3, 4, 1], "s": "0011", "L": [3, 4, 5, 6]},
    {"n": 2, "p": [1, 2], "s": "11", "L": [BIG, 1]},
]))

# Input 15: n=12, single long cycle, alternating s, L includes k-1,k,k+1,2k-1,2k,2k+1,3k,3k+1,BIG
cases.append(make_case(1, [{
    "n": 12,
    "p": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1],
    "s": "010101010101",
    "L": [11, 12, 13, 23, 24, 25, 0, 1, 2, 36, 37, BIG],
}]))

print("Test Cases:")
for i, tc in enumerate(cases, 1):
    print(f"Input {i}:")
    print(tc)
    print()
