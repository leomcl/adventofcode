# so loop thorugh string find first largest number then next largest number after that
# 987654321111111


def get_batteries_part2(row, digits_left, prev_index, digits_array):
    if digits_left == 0:
        number_string = "".join(map(str, digits_array))
        return int(number_string)

    battery = 0

    for i in range(prev_index + 1, len(row) - digits_left):
        if int(row[i]) > battery:
            battery = int(row[i])
            prev_index = i
    
    digits_array.append(int(battery))

    return get_batteries_part2(row, digits_left - 1, prev_index, digits_array)

def get_batteries_greedy(row, target_length=12):
    result = []
    last_index = -1 
    
    for i in range(target_length):
        digits_needed_after_this = target_length - (i + 1)
        
        search_end = len(row) - digits_needed_after_this
        
        window = row[last_index + 1 : search_end]
        
        best_digit = max(window)
        
        index_in_window = window.find(best_digit)
        actual_index = last_index + 1 + index_in_window
        
        result.append(best_digit)
        last_index = actual_index
        
    return int("".join(result))

def get_data(file_path):
    with open(file_path, 'r') as f:
        data = f.read().splitlines()

    return data

data = get_data('input.csv')
total = 0

for row in data:
    total += get_batteries_greedy(row, 12)

print(total)