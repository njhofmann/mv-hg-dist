from functools import cache, reduce
from typing import List, Tuple

@cache
def fact(n: int) -> int:
    if n < 0:
        raise ValueError(n)
    return 1 if n <= 1 else n * fact(n-1)

@cache
def choose(group_sz: int, n: int) -> float:
    return fact(group_sz) / (fact(n) * (fact(group_sz-n)))


def multivar_hypgeo_dist(group_sizes: List[int], successes_per_group: List[int], sample_size: int) -> float:
    total_sz = sum(group_sizes)
    divisor = choose(total_sz, sample_size)  # N choose n
    numerators = [choose(g, n) for g, n in zip(group_sizes, successes_per_group)]

    # create a fake "outgroup" for all groups not given successes in sample
    # (N - sum(K_i)) choose (n - sum(k_i))
    if any(x == 0 for x in successes_per_group):
        outgroup_sz = total_sz - sum([group_sizes[i] for i in range(len(successes_per_group)) if successes_per_group[i] > 0])
        not_group = choose(outgroup_sz, sample_size - sum(successes_per_group))
        numerators.append(not_group)

    # (K_1 choose k_1) * ... * (K_i choose k_i) * ... * ((N - sum(K_i)) choose (n - sum(k_i)))
    return reduce(lambda x, y: x*y, numerators, 1) / divisor


if __name__ == '__main__':
    cum_sum = sum(multivar_hypgeo_dist([36, 20, 20, 10, 10], [i, 0, 0, 0, 0], 7) for i in range(3,8))
    print(cum_sum)