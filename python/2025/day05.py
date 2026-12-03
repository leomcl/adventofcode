# brute force way
# for every id, go through each range one a time and chek if it is in range
# if it is not in any range then false else if in one of the ranges true

# optimized way
# sort the ranges by start value
# merge overlapping ranges
# then go through merged ranges and check if id is in any of the ranges


def sort_ranges(ranges):
    sorted_ranges = sorted(ranges, key=lambda x: int(x.split('-')[0]))
    return sorted_ranges

def merge_ranges(ranges):
    merged = []
    for current in ranges:
        if not merged:
            merged.append(current)
        else:
            last = merged[-1]
            last_start, last_end = map(int, last.split('-'))
            current_start, current_end = map(int, current.split('-'))

            if current_start <= last_end:  # Overlap
                merged[-1] = f"{last_start}-{max(last_end, current_end)}"
            else:
                merged.append(current)
    return merged 

def how_many_fresh(merged_ranges):
    fresh = 0

    for range in merged_ranges:
        start, end = map(int, range.split('-'))
        fresh += (end - start + 1)
    
    return fresh

def get_data(file_path):
    with open(file_path, 'r') as f:
        data = f.read().splitlines()

    return data


if __name__ == "__main__":
    data = get_data('input.csv')
    sorted_ranges = sort_ranges(data)
    merged_ranges = merge_ranges(sorted_ranges)
    fresh_count = how_many_fresh(merged_ranges)
    print(fresh_count)
