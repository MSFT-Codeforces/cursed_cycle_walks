
from __future__ import annotations

import os
from typing import List, Tuple


def _normalize_newlines(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


class _InputParser:
    __slots__ = ("tokens", "idx")

    def __init__(self, text: str):
        self.tokens = text.split()
        self.idx = 0

    def _need(self) -> str:
        if self.idx >= len(self.tokens):
            raise ValueError("Unexpected end of input while parsing.")
        tok = self.tokens[self.idx]
        self.idx += 1
        return tok

    def int(self) -> int:
        tok = self._need()
        try:
            return int(tok)
        except Exception:
            raise ValueError(f"Expected integer in input, got {tok!r}.")

    def str(self) -> str:
        return self._need()

    def int_list(self, n: int) -> List[int]:
        if n < 0:
            raise ValueError("Negative list length requested while parsing input.")
        return [self.int() for _ in range(n)]


def _parse_problem_input(input_text: str) -> Tuple[int, list[tuple[int, list[int], str, list[int]]]]:
    """
    Parses input according to the statement.
    Returns (t, cases) where case is (n, p_list, s, L_list).
    """
    input_text = _normalize_newlines(input_text)
    p = _InputParser(input_text)
    t = p.int()
    if t < 1:
        raise ValueError(f"Invalid t in input: {t}")
    cases = []
    for ci in range(1, t + 1):
        n = p.int()
        if n < 1:
            raise ValueError(f"Invalid n in input for case {ci}: {n}")
        perm = p.int_list(n)
        s = p.str()
        if len(s) != n:
            raise ValueError(f"Invalid string length in input for case {ci}: expected {n}, got {len(s)}")
        L = p.int_list(n)
        cases.append((n, perm, s, L))
    return t, cases


def _is_nonneg_int_token(tok: str) -> bool:
    """
    Token-level validation for an output integer:
    - allow digits, possibly with leading zeros
    - optionally allow leading '+'
    - disallow '-' (values must be non-negative)
    """
    if tok == "":
        return False
    if tok[0] == "+":
        return len(tok) > 1 and tok[1:].isdigit()
    return tok.isdigit()


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    """
    Verifies contestant output against format and constraints checkable
    without solving the full problem.

    Enforced:
      - Exactly t output lines (one per test case).
      - Each line contains exactly n non-negative integers separated by SINGLE spaces
        (no leading/trailing spaces; no tabs; no multiple spaces).
      - Each reported G(i) satisfies: 0 <= G(i) <= L_i.
      - Special cases (necessary conditions):
          * If L_i == 0 then G(i) == 0.
          * If L_i == 1 then G(i) == 1 iff s_i == '0' else 0.
          * If p_i == i (fixed point) then walk repeats i forever, so
            G(i) == L_i if s_i == '0' else 0.
    """
    try:
        t, cases = _parse_problem_input(input_text)
    except Exception as e:
        return (False, f"Checker error: failed to parse input: {e}")

    out = _normalize_newlines(output_text)

    # Allow exactly one trailing newline at EOF.
    if out.endswith("\n"):
        out_core = out[:-1]
    else:
        out_core = out

    # Disallow any trailing spaces/tabs at EOF.
    if out_core and out_core[-1] in " \t":
        return (False, "Output has trailing whitespace at end of file (only a single trailing newline is allowed).")

    lines = [] if out_core == "" else out_core.split("\n")

    if len(lines) != t:
        return (False, f"Expected exactly {t} output line(s), got {len(lines)}.")

    MAX_L = 10**18

    for ci, (n, perm, s, L) in enumerate(cases, start=1):
        line = lines[ci - 1]

        # Strict per-line whitespace rules.
        if line == "":
            return (False, f"Case {ci}: output line is empty, expected {n} integers.")
        if line != line.strip(" "):
            return (False, f"Case {ci}: output line has leading/trailing spaces.")
        if "\t" in line:
            return (False, f"Case {ci}: output line contains a tab character; only spaces are allowed.")
        if "  " in line:
            return (False, f"Case {ci}: output line contains multiple consecutive spaces.")

        toks = line.split(" ")
        if len(toks) != n:
            return (False, f"Case {ci}: expected {n} integer(s) on the line, got {len(toks)}.")

        for i in range(n):
            tok = toks[i]
            if not _is_nonneg_int_token(tok):
                return (False, f"Case {ci}, position {i+1}: token {tok!r} is not a valid non-negative integer.")
            try:
                val = int(tok)
            except Exception:
                return (False, f"Case {ci}, position {i+1}: token {tok!r} is not parseable as integer.")

            if val < 0:
                return (False, f"Case {ci}, position {i+1}: value {val} is negative, expected non-negative.")

            Li = L[i]
            # Input constraint says 0 <= L_i <= 1e18; if violated, it's an input issue, but guard anyway.
            if Li < 0 or Li > MAX_L:
                return (False, f"Checker error: input L_{i+1}={Li} in case {ci} is out of expected range [0..1e18].")

            if val > Li:
                return (False, f"Case {ci}, position {i+1}: value {val} cannot exceed L_i={Li}.")

            # Necessary special-case constraints.
            if Li == 0 and val != 0:
                return (False, f"Case {ci}, position {i+1}: L_i=0 so output must be 0, got {val}.")

            if Li == 1:
                expected = 1 if s[i] == "0" else 0
                if val != expected:
                    return (False, f"Case {ci}, position {i+1}: L_i=1 so output must equal (s_i=='0')={expected}, got {val}.")

            # Fixed point: p_i == i (note perm is 1-based in input)
            if perm[i] == i + 1:
                expected = Li if s[i] == "0" else 0
                if val != expected:
                    return (False, f"Case {ci}, position {i+1}: p_i=i (fixed point), expected {expected}, got {val}.")

    return (True, "OK")


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH", "")
    out_path = os.environ.get("OUTPUT_PATH", "")
    if not in_path or not out_path:
        print("False")
    else:
        with open(in_path, "r", encoding="utf-8") as f:
            input_text = f.read()
        with open(out_path, "r", encoding="utf-8") as f:
            output_text = f.read()
        ok, _reason = check(input_text, output_text)
        print("True" if ok else "False")
