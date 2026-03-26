def generate_partitions(n, max_block_size, num_parts):
    def backtrack(start, path):
        if len(path) > num_parts or start > n:
            return
        if start == n and len(path) == num_parts:
            partitions.append(path[:])
            return
        for size in range(1, max_block_size + 1):
            if start + size <= n:
                path.append((start, start + size))
                backtrack(start + size, path)
                path.pop()

    partitions = []
    backtrack(0, [])
    return partitions


def assign_operators(cycle_times, num_operators, max_block_size):
    n = len(cycle_times)
    best_max = float('inf')
    best_assignment = None

    partitions = generate_partitions(n, max_block_size, num_operators)

    for blocks in partitions:
        operator_times = []
        for start, end in blocks:
            operator_times.append(sum(cycle_times[start:end]))
        max_time = max(operator_times)

        if max_time < best_max:
            best_max = max_time
            best_assignment = (blocks, operator_times)

    return best_assignment, best_max
