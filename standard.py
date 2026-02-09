"""
Compute, for each start vertex in a permutation graph, how many cursed vertices
appear in the first L steps of the walk starting there.
"""

import sys


def compute_cursed_counts(
    vertex_count: int,
    next_vertex: list[int],
    safety_string: str,
    prefix_lengths: list[int],
) -> list[int]:
    """
    Compute G(1..n) for one test case.

    Args:
        vertex_count: Number of vertices n.
        next_vertex: Zero-based permutation mapping; next_vertex[u] is the next
            vertex visited from u.
        safety_string: String of length n with '0' for cursed and '1' for safe.
        prefix_lengths: List L of length n, where L[u] is the prefix length.

    Returns:
        A list of length n where result[u] equals G(u+1).
    """
    visited = [False] * vertex_count
    position_in_cycle = [-1] * vertex_count
    result = [0] * vertex_count

    for start_vertex in range(vertex_count):
        if visited[start_vertex]:
            continue

        current_vertex = start_vertex
        cycle_vertices: list[int] = []

        while not visited[current_vertex]:
            visited[current_vertex] = True
            position_in_cycle[current_vertex] = len(cycle_vertices)
            cycle_vertices.append(current_vertex)
            current_vertex = next_vertex[current_vertex]

        cycle_length = len(cycle_vertices)
        cursed_flags = [
            1 if safety_string[vertex] == "0" else 0
            for vertex in cycle_vertices
        ]
        total_cursed_in_cycle = sum(cursed_flags)

        prefix_cursed = [0] * (2 * cycle_length + 1)
        for doubled_index in range(2 * cycle_length):
            prefix_cursed[doubled_index + 1] = (
                prefix_cursed[doubled_index]
                + cursed_flags[doubled_index % cycle_length]
            )

        for vertex in cycle_vertices:
            prefix_length = prefix_lengths[vertex]
            full_loops, remainder = divmod(prefix_length, cycle_length)
            start_position = position_in_cycle[vertex]

            remainder_cursed = (
                prefix_cursed[start_position + remainder]
                - prefix_cursed[start_position]
            )
            result[vertex] = (
                full_loops * total_cursed_in_cycle + remainder_cursed
            )

    return result


def main() -> None:
    """
    Read input, solve all test cases, and write outputs.
    """
    data_iterator = iter(sys.stdin.buffer.read().split())
    test_case_count = int(next(data_iterator))
    output_lines: list[str] = []

    for _case_index in range(test_case_count):
        vertex_count = int(next(data_iterator))

        next_vertex = [
            int(next(data_iterator)) - 1
            for _vertex_index in range(vertex_count)
        ]
        safety_string = next(data_iterator).decode()

        prefix_lengths = [
            int(next(data_iterator))
            for _vertex_index in range(vertex_count)
        ]

        result = compute_cursed_counts(
            vertex_count=vertex_count,
            next_vertex=next_vertex,
            safety_string=safety_string,
            prefix_lengths=prefix_lengths,
        )
        output_lines.append(" ".join(str(value) for value in result))

    sys.stdout.write("\n".join(output_lines))


if __name__ == "__main__":
    main()