from collections import Counter
from math import prod

def solution(input="input.txt") -> int:
    with open(input) as f:
        counts = Counter(int(line) for line in f if line.strip());

    top3 = [num for num, _ in counts.most_common(3)]

    return prod(top3)

if __name__ == '__main__':
    print(solution());
