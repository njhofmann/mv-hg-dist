from argparse import ArgumentParser, Namespace
from typing import List, Union, Tuple

from ranges import find_valid_ranges
from mvhgd import multivar_hypgeo_dist

Success = Union[int, Tuple[int, int]]

def parse_raw_successes(raw_successes: List[str]) -> List[Success]:
    def parse(success: str) -> Success:
        print(success)
        try:
            try:
                parsed_success = int(success)

                if parsed_success < 0:
                    raise ValueError('int success must be >= 0')

                return parsed_success
            except ValueError:
                a, b = success.split('-', maxsplit=1)
                a = int(a)
                b = int(b)

                if a >= b:
                    raise ValueError(f'raw range {success} have a smaller number first')

                return (a, b)
        except Exception:
            raise ValueError(f'group success must be a single positive integer, or a raw range of two positive integers in the form of "X-Y" where X < Y')

    return list(map(parse, raw_successes))


def parse_args() -> Namespace:
    parser = ArgumentParser('mvhg')
    parser.add_argument('--groups', '-g', type=int, nargs='+', required=True, help='size of each group in the set')
    parser.add_argument('--sample-size', '-s', type=int, required=True, help='number of samples drawn from the total set')
    parser.add_argument('--successes', '-c', type=str, nargs='+', help='desired successes for each group. either an positive int or range in form of "3-4" (inclusive). else group should be given as 0')
    return parser.parse_args()


if __name__ == '__main__':
    args = parse_args()
    sample_size = args.sample_size
    if sample_size < 1:
        raise ValueError('sample size must be positive')

    print(args.successes)
    successes = parse_raw_successes(args.successes)

    groups = args.groups
    for i, g in enumerate(groups):
        if g < 1:
            raise ValueError('group size must be positive')

        group_success = successes[i]
        if isinstance(group_success, int):
            if g < group_success:
                raise ValueError(f'{i}th group must be >= number of successes for it')
        else:
            if g < group_success[1]:
                raise ValueError(f'{i}th group must be >= number of successes for it')

    if len(successes) != len(groups):
        raise ValueError(f'there must be a success for each group')

    all_ranges = find_valid_ranges(successes, sample_size)
    total_prob = 0
    for r in all_ranges:
        print(r)  # TODO extra thing bein gadded
        prob = multivar_hypgeo_dist(groups, r, sample_size)
        print(r, prob)
    print(total_prob)
