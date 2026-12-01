from collections import Counter
from math import prod

def part1(input="input.txt", n=3) -> int:
    with open(input) as f:
        counts = Counter(int(line) for line in f if line.strip());

    top3 = [num for num, _ in counts.most_common(n)]

    return prod(top3)

def part2(input="input.txt", n=3) -> int:
    with open(input) as f:
        counts = Counter(int(line) for line in f if line.strip());

    top3 = [num for num, _ in counts.most_common()[:-n-1:-1]]

    return prod(top3)

if __name__ == '__main__':
    print(f' most_common(3): {part1()}');
    print(f'least_common(3): {part2()}');
