from typing import Union, Tuple, List, Optional


def _find_valid_ranges_helper(ranges: List[Union[Tuple[int, int], int]], max_count: int, idx: int) -> List[List[Tuple[int, ...]]]:
    if all(map(lambda x: isinstance(x, int), ranges)):
        rem = max_count - sum(ranges)
        if rem > 0:
            # create dummy group for leftovers
            ranges.append(rem)
            return [ranges]
        elif rem == 0:
            return [ranges]
        return []
 
    counts = []
    # everything before the pointer is a int
    cur_idx = idx + 1
    count = ranges[cur_idx]
    match count:
        case int():
            counts.extend(_find_valid_ranges_helper(ranges, max_count, cur_idx))
        case tuple((int() as x, int() as y)):
            for c in range(x, y+1):
                new_ranges = [*ranges[:cur_idx], c, *ranges[cur_idx+1:]]
                counts.extend(_find_valid_ranges_helper(new_ranges, max_count, cur_idx))
        case _:
            raise RuntimeError()
                

    return counts

def find_valid_ranges(ranges: List[Union[Tuple[int, int], int]], max_count: int) -> List[List[int]]:
    return _find_valid_ranges_helper(ranges, max_count, -1)


if __name__ == '__main__':
    print(find_valid_ranges([(3, 4), (5, 6)], 10))