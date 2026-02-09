
import sys

MAX_T = 2 * 10**5
MAX_N = 2 * 10**5
MAX_SUM_N = 2 * 10**5
MAX_L = 10**18

def is_nonneg_int_token(tok: str) -> bool:
    return tok.isdigit()

def parse_int_token(tok: str):
    try:
        return int(tok)
    except Exception:
        return None

def check_line_no_outer_spaces(line: str) -> bool:
    return line == line.strip()

def split_single_spaces(line: str):
    # Enforce: no leading/trailing spaces; tokens separated by single spaces; no consecutive spaces.
    if not check_line_no_outer_spaces(line):
        return None
    if line == "":
        return []
    parts = line.split(" ")
    if any(p == "" for p in parts):
        return None
    return parts

def validate() -> bool:
    try:
        raw = sys.stdin.buffer.read()
        try:
            data = raw.decode()
        except UnicodeDecodeError:
            return False

        lines = data.splitlines()

        # Strict: no empty lines anywhere
        if len(lines) < 1:
            return False
        if any(line == "" for line in lines):
            return False

        # First line: t
        parts = split_single_spaces(lines[0])
        if parts is None or len(parts) != 1 or not is_nonneg_int_token(parts[0]):
            return False
        t = parse_int_token(parts[0])
        if t is None or not (1 <= t <= MAX_T):
            return False

        # Strict: exactly 4 lines per test case + first line
        expected_lines = 1 + 4 * t
        if len(lines) != expected_lines:
            return False

        idx = 1
        sum_n = 0

        for _ in range(t):
            # Line: n
            parts = split_single_spaces(lines[idx])
            if parts is None or len(parts) != 1 or not is_nonneg_int_token(parts[0]):
                return False
            n = parse_int_token(parts[0])
            if n is None or not (1 <= n <= MAX_N):
                return False
            sum_n += n
            if sum_n > MAX_SUM_N:
                return False
            idx += 1

            # Line: permutation p
            parts = split_single_spaces(lines[idx])
            if parts is None or len(parts) != n:
                return False

            seen = [False] * (n + 1)
            for tok in parts:
                if not is_nonneg_int_token(tok):
                    return False
                val = parse_int_token(tok)
                if val is None or not (1 <= val <= n):
                    return False
                if seen[val]:
                    return False
                seen[val] = True
            idx += 1

            # Line: string s
            s_line = lines[idx]
            if not check_line_no_outer_spaces(s_line):
                return False
            # Strict: no spaces/tabs inside string line
            if " " in s_line or "\t" in s_line:
                return False
            if len(s_line) != n:
                return False
            if any(ch not in "01" for ch in s_line):
                return False
            idx += 1

            # Line: L array
            parts = split_single_spaces(lines[idx])
            if parts is None or len(parts) != n:
                return False
            for tok in parts:
                if not is_nonneg_int_token(tok):
                    return False
                val = parse_int_token(tok)
                if val is None or not (0 <= val <= MAX_L):
                    return False
            idx += 1

        return idx == len(lines)
    except Exception:
        return False

if __name__ == "__main__":
    print("True" if validate() else "False")
