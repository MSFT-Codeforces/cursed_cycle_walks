
# Generates 15 edge inputs for the problem "Cursed Cycle Walks"
# Prints them in the required format:
# Test Cases:
# Input 1:
# <...>
# ...
# Input 15:
# <...>

def build_input(cases):
    out = []
    out.append(str(len(cases)))  # t
    for (n, p, s, L) in cases:
        out.append(str(n))
        out.append(" ".join(map(str, p)))
        out.append(s)
        out.append(" ".join(map(str, L)))
    return "\n".join(out)

inputs = []

# Input 1: n=1, cursed, L=0 (tests L=0 special case)
inputs.append(build_input([
    (1, [1], "0", [0])
]))

# Input 2: n=1, cursed, L=1e18 (tests huge L on 1-cycle)
inputs.append(build_input([
    (1, [1], "0", [10**18])
]))

# Input 3: n=1, safe, L=1e18 (all safe => always 0)
inputs.append(build_input([
    (1, [1], "1", [10**18])
]))

# Input 4: n=2, single 2-cycle, mixed s, includes L=0 and L>k
inputs.append(build_input([
    (2, [2, 1], "01", [0, 3])
]))

# Input 5: n=3, single 3-cycle, alternating cursed/safe, L around k (2,3,4)
inputs.append(build_input([
    (3, [2, 3, 1], "010", [2, 3, 4])
]))

# Input 6: n=4, all fixed points, mixed s, L includes 0 and huge
inputs.append(build_input([
    (4, [1, 2, 3, 4], "0011", [0, 1, 10**18, 2])
]))

# Input 7: n=5, two cycles (2 and 3), one cursed per cycle, L hits k, k+1, 2k
# cycles: (1 2), (3 4 5)
inputs.append(build_input([
    (5, [2, 1, 4, 5, 3], "10110", [2, 3, 3, 4, 6])
]))

# Input 8: n=6, three 2-cycles, all cursed, L includes huge and 0
# cycles: (1 2), (3 4), (5 6)
inputs.append(build_input([
    (6, [2, 1, 4, 3, 6, 5], "000000", [1, 2, 10**18, 10**18 - 1, 0, 3])
]))

# Input 9: n=7, single long cycle, skewed s (first part cursed), L includes multiples of k and huge
inputs.append(build_input([
    (7, [2, 3, 4, 5, 6, 7, 1], "0000111", [7, 8, 6, 0, 14, 1, 10**18])
]))

# Input 10: n=8, mixed cycle lengths: 1,1,2,4; L includes exact multiples for 4-cycle
# cycles: (1), (2), (3 4), (5 6 7 8)
inputs.append(build_input([
    (8, [1, 2, 4, 3, 6, 7, 8, 5], "01011001", [0, 5, 2, 3, 4, 8, 9, 16])
]))

# Input 11: n=10, single long cycle, alternating s, all L=1 (tests "start counts as first")
p11 = list(range(2, 11)) + [1]
s11 = "".join("0" if i % 2 == 1 else "1" for i in range(1, 11))  # 0101010101
inputs.append(build_input([
    (10, p11, s11, [1] * 10)
]))

# Input 12: t=5 in one file (tests reinitialization across test cases)
inputs.append(build_input([
    (1, [1], "0", [1]),                           # 1-cycle, cursed, L=1
    (2, [2, 1], "10", [2, 0]),                    # 2-cycle, mixed, includes L=0
    (3, [2, 3, 1], "111", [0, 5, 3]),             # all safe
    (4, [1, 2, 3, 4], "0000", [1, 2, 3, 10**18]), # all cursed fixed points
    (5, [2, 3, 4, 5, 1], "00101", [4, 5, 6, 7, 8])# 5-cycle, mixed, L>k
]))

# Input 13: n=200000, single long cycle, alternating s, all L huge (stress)
n13 = 200000
p13 = list(range(2, n13 + 1)) + [1]
s13 = "".join("0" if i % 2 == 1 else "1" for i in range(1, n13 + 1))
L13 = [10**18] * n13
inputs.append(build_input([
    (n13, p13, s13, L13)
]))

# Input 14: many test cases with tiny n (stress per-test overhead), sum n small enough
# t=2000, each n=1 with varying s and L (0, 1, 1e18, 1e18-1)
cases14 = []
Ls = [0, 1, 10**18, 10**18 - 1]
for i in range(2000):
    s = "0" if (i % 2 == 0) else "1"
    cases14.append((1, [1], s, [Ls[i % 4]]))
inputs.append(build_input(cases14))

# Input 15: n=9, three 3-cycles, varied s per cycle (all cursed / mixed / all safe), mixed L incl huge
# cycles: (1 2 3), (4 5 6), (7 8 9)
inputs.append(build_input([
    (9, [2, 3, 1, 5, 6, 4, 8, 9, 7], "000101111", [0, 1, 3, 4, 6, 10**18, 2, 5, 9])
]))

# Print in the requested labeled format
print("Test Cases:")
for idx, inp in enumerate(inputs, 1):
    print(f"Input {idx}:")
    print(inp)
    if idx != len(inputs):
        print()
