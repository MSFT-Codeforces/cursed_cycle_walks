
import sys, random

def ints_line(a):
    return " ".join(map(str, a))

def big_cycle_perm(n):
    # p_i = i+1, p_n = 1
    return list(range(2, n + 1)) + [1]

def fixed_points_perm(n):
    return list(range(1, n + 1))

def two_cycles_perm(n):
    # n must be even
    p = [0] * n
    for i in range(0, n, 2):
        p[i] = i + 2
        p[i + 1] = i + 1
    return p

def build_consecutive_cycles_perm(n, lengths):
    p = [0] * (n + 1)
    cur = 1
    for k in lengths:
        start = cur
        end = cur + k - 1
        # link start->start+1->...->end->start
        for x in range(start, end):
            p[x] = x + 1
        p[end] = start
        cur += k
    assert cur == n + 1
    return p[1:]

def write_block_header(k):
    sys.stdout.write(f"Input {k}:\n")

def write_input_single_case(n, p, s, L):
    sys.stdout.write("1\n")
    sys.stdout.write(str(n) + "\n")
    sys.stdout.write(ints_line(p) + "\n")
    sys.stdout.write(s + "\n")
    sys.stdout.write(ints_line(L) + "\n")

def write_lines_chunked(line_iter, chunk_size=20000):
    buf = []
    for line in line_iter:
        buf.append(line)
        if len(buf) >= chunk_size:
            sys.stdout.write("".join(buf))
            buf.clear()
    if buf:
        sys.stdout.write("".join(buf))

def main():
    random.seed(123456)

    sys.stdout.write("Test Cases: \n")

    # -------------------------
    # Input 1: Max n, single long cycle, alternating s, L hits many boundaries
    # -------------------------
    write_block_header(1)
    n1 = 200000
    p1 = big_cycle_perm(n1)
    s1 = "".join("0" if (i % 2 == 1) else "1" for i in range(1, n1 + 1))  # 0101...
    L1 = []
    for i in range(1, n1 + 1):
        r = i % 6
        if r == 0:
            L1.append(0)
        elif r == 1:
            L1.append(1)
        elif r == 2:
            L1.append(n1 - 1)
        elif r == 3:
            L1.append(n1)
        elif r == 4:
            L1.append(n1 + 1)
        else:
            L1.append(10**18)
    write_input_single_case(n1, p1, s1, L1)
    sys.stdout.write("\n")

    # -------------------------
    # Input 2: Max n, all fixed points, s half cursed then safe, large varied L
    # -------------------------
    write_block_header(2)
    n2 = 200000
    p2 = fixed_points_perm(n2)
    s2 = "0" * (n2 // 2) + "1" * (n2 - n2 // 2)
    L2 = []
    for i in range(1, n2 + 1):
        if i % 3 == 0:
            L2.append(10**18)
        elif i % 3 == 1:
            L2.append(0)
        else:
            L2.append(i)  # small increasing
    write_input_single_case(n2, p2, s2, L2)
    sys.stdout.write("\n")

    # -------------------------
    # Input 3: Max n, all 2-cycles, all cursed, extreme L patterns
    # -------------------------
    write_block_header(3)
    n3 = 200000
    p3 = two_cycles_perm(n3)
    s3 = "0" * n3
    L3 = []
    for i in range(1, n3 + 1):
        r = i % 5
        if r == 0:
            L3.append(10**18)
        elif r == 1:
            L3.append(10**18 - 1)
        elif r == 2:
            L3.append(2)
        elif r == 3:
            L3.append(1)
        else:
            L3.append(0)
    write_input_single_case(n3, p3, s3, L3)
    sys.stdout.write("\n")

    # -------------------------
    # Input 4: Max n, many cycles of distinct lengths (1..631 plus 604),
    #          exactly one cursed per cycle, L around cycle boundaries + huge
    # -------------------------
    write_block_header(4)
    n4 = 200000
    lengths4 = list(range(1, 632))  # sum = 199396
    lengths4.append(604)            # total = 200000
    assert sum(lengths4) == n4
    p4 = build_consecutive_cycles_perm(n4, lengths4)

    # s: first node in each cycle cursed, others safe
    s4_chars = []
    for k in lengths4:
        s4_chars.append('0')
        if k > 1:
            s4_chars.extend('1' for _ in range(k - 1))
    s4 = "".join(s4_chars)
    assert len(s4) == n4

    # L: per node, values depend on its position within its cycle
    L4 = [0] * n4
    idx = 0
    for k in lengths4:
        for pos in range(k):
            r = pos % 5
            if r == 0:
                L4[idx] = k - 1  # k>=1 always
            elif r == 1:
                L4[idx] = k
            elif r == 2:
                L4[idx] = k + 1
            elif r == 3:
                L4[idx] = 2 * k
            else:
                L4[idx] = 10**18
            idx += 1
    write_input_single_case(n4, p4, s4, L4)
    sys.stdout.write("\n")

    # -------------------------
    # Input 5: Max t boundary style: t=200000, n=1 each (sum n=200000)
    #          tests per-test init, L=0/1/1e18, s alternates
    # -------------------------
    write_block_header(5)
    t5 = 200000
    sys.stdout.write(str(t5) + "\n")

    def gen5():
        for i in range(t5):
            s = "0" if (i % 2 == 0) else "1"
            if i % 3 == 0:
                L = "0"
            elif i % 3 == 1:
                L = "1"
            else:
                L = str(10**18)
            yield "1\n"      # n
            yield "1\n"      # p
            yield s + "\n"   # s
            yield L + "\n"   # L
    write_lines_chunked(gen5())
    sys.stdout.write("\n")

    # -------------------------
    # Input 6: Many test cases, n=2 each (t=100000, sum n=200000)
    #          2-cycle, alternating s, varied L including boundaries and huge
    # -------------------------
    write_block_header(6)
    t6 = 100000
    sys.stdout.write(str(t6) + "\n")

    def gen6():
        for i in range(t6):
            s = "01" if (i % 2 == 0) else "10"
            r = i % 6
            if r == 0:
                L = "0 0"
            elif r == 1:
                L = "1 1"
            elif r == 2:
                L = "2 2"
            elif r == 3:
                L = "3 3"
            elif r == 4:
                L = f"{10**18} {10**18 - 1}"
            else:
                L = f"{10**18 - 12345} {10**18}"
            yield "2\n"      # n
            yield "2 1\n"    # p
            yield s + "\n"   # s
            yield L + "\n"   # L
    write_lines_chunked(gen6())
    sys.stdout.write("\n")

    # -------------------------
    # Input 7: Max n, single long cycle, only one cursed vertex,
    #          L includes exact multiples and near-multiples of n and huge
    # -------------------------
    write_block_header(7)
    n7 = 200000
    p7 = big_cycle_perm(n7)
    s7 = "0" + "1" * (n7 - 1)  # only vertex 1 cursed
    L7 = []
    for i in range(1, n7 + 1):
        r = i % 7
        if r == 0:
            L7.append(0)
        elif r == 1:
            L7.append(1)
        elif r == 2:
            L7.append(n7 - 1)
        elif r == 3:
            L7.append(n7)
        elif r == 4:
            L7.append(n7 + 1)
        elif r == 5:
            L7.append(2 * n7)
        else:
            L7.append(10**18)
    write_input_single_case(n7, p7, s7, L7)
    sys.stdout.write("\n")

    # -------------------------
    # Input 8: Large odd n, single long cycle, all safe,
    #          L varied including huge
    # -------------------------
    write_block_header(8)
    n8 = 199999
    p8 = big_cycle_perm(n8)
    s8 = "1" * n8
    L8 = []
    for i in range(1, n8 + 1):
        r = i % 8
        if r == 0:
            L8.append(0)
        elif r == 1:
            L8.append(1)
        elif r == 2:
            L8.append(n8 - 1)
        elif r == 3:
            L8.append(n8)
        elif r == 4:
            L8.append(n8 + 1)
        elif r == 5:
            L8.append(10**18)
        elif r == 6:
            L8.append(10**18 - 999999)
        else:
            L8.append(2 * n8 + 1)
    write_input_single_case(n8, p8, s8, L8)
    sys.stdout.write("\n")

    # -------------------------
    # Input 9: Max n, many small cycles with only lengths 2 and 3 (repeated),
    #          random-ish s, L uses boundary values for k in {2,3} + huge
    # -------------------------
    write_block_header(9)
    n9 = 200000
    lengths9 = [2, 3] * (n9 // 5)  # sum = 200000
    p9 = build_consecutive_cycles_perm(n9, lengths9)

    rnd9 = random.Random(2025)
    s9 = "".join('0' if rnd9.random() < 0.4 else '1' for _ in range(n9))

    L9 = [0] * n9
    idx = 0
    for k in lengths9:
        for pos in range(k):
            rr = idx % 5
            if rr == 0:
                L9[idx] = 0
            elif rr == 1:
                L9[idx] = 1
            elif rr == 2:
                L9[idx] = k
            elif rr == 3:
                L9[idx] = k + 1
            else:
                L9[idx] = 10**18
            idx += 1
    write_input_single_case(n9, p9, s9, L9)
    sys.stdout.write("\n")

    # -------------------------
    # Input 10: Max n, fully random permutation, random s, L mixed huge and boundary-like
    # -------------------------
    write_block_header(10)
    n10 = 200000
    perm = list(range(1, n10 + 1))
    rnd10 = random.Random(424242)
    rnd10.shuffle(perm)
    p10 = perm

    s10 = "".join('0' if rnd10.random() < 0.5 else '1' for _ in range(n10))

    choices_small = [0, 1, n10 - 1, n10, n10 + 1, 2 * n10]
    L10 = []
    for i in range(n10):
        r = rnd10.random()
        if r < 0.25:
            L10.append(choices_small[(i + rnd10.randrange(6)) % 6])
        elif r < 0.75:
            L10.append(10**18)
        else:
            L10.append(10**18 - rnd10.randrange(0, 10**6))
    write_input_single_case(n10, p10, s10, L10)

if __name__ == "__main__":
    main()
