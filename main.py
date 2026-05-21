import sys


def read_all_lines(data, index):
    if index >= len(data):
        return []
    return [data[index]] + read_all_lines(data, index + 1)


def parse_ints(tokens, index, acc):
    if index >= len(tokens):
        return acc
    token = tokens[index].strip()
    if token == "":
        return parse_ints(tokens, index + 1, acc)
    return parse_ints(tokens, index + 1, acc + [int(token)])


def sum_fourth_power(numbers, index):
    if index >= len(numbers):
        return 0
    n = numbers[index]
    contribution = n ** 4 if n <= 0 else 0
    return contribution + sum_fourth_power(numbers, index + 1)


def process_cases(lines, pos, n_cases, results):
    if n_cases == 0:
        return results

    x_line = lines[pos].strip()
    x = int(x_line)
    nums_line = lines[pos + 1].strip()

    tokens = nums_line.split(" ")
    numbers = parse_ints(tokens, 0, [])

    if len(numbers) != x:
        result = -1
    else:
        result = sum_fourth_power(numbers, 0)

    return process_cases(lines, pos + 2, n_cases - 1, results + [result])


def print_results(results, index):
    if index >= len(results):
        return
    print(results[index])
    print_results(results, index + 1)


def main():
    sys.setrecursionlimit(100000)
    raw = sys.stdin.read()
    all_lines = raw.splitlines()

    lines = parse_ints([], 0, [])  # reset
    # Filter blank lines isn't needed; we trust input format per spec

    n = int(all_lines[0].strip())
    results = process_cases(all_lines, 1, n, [])
    print_results(results, 0)


if __name__ == "__main__":
    main()
