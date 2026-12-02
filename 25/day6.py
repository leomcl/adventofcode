def compute(nums, operation):
    if not nums:
        return 0
        
    total = nums[0]
    
    for num in nums[1:]:
        if operation == '*':
            total *= num
        elif operation == '+':
            total += num
            
    return total

def parse_vertical_number(column_chars):
    digits = column_chars[:-1] 
    num_str = "".join(digits).replace(" ", "")
    
    if num_str:
        return int(num_str)
    return None

def get_column(data, col_index):
    return [row[col_index] for row in data]

def get_data(filename):
    with open(filename, mode='r') as file:
        lines = [line.rstrip('\n') for line in file]
    
    max_len = max(len(line) for line in lines)
    cleaned_data = [line.ljust(max_len) for line in lines]
    
    return cleaned_data

if __name__ == "__main__":
    data = get_data('input.txt')
    final_total = 0
    
    current_problem_nums = []
    current_op = None

    width = len(data[0])
    for i in range(width - 1, -1, -1):
        col = get_column(data, i)
        
        if all(c == ' ' for c in col):
            if current_problem_nums:
                part_total = compute(current_problem_nums, current_op)
                final_total += part_total
                
                # Reset buffers for the next problem
                current_problem_nums = []
                current_op = None
        else:
            number = parse_vertical_number(col)
            if number is not None:
                current_problem_nums.append(number)
            
            bottom_char = col[-1]
            if bottom_char in ['+', '*']:
                current_op = bottom_char

    if current_problem_nums:
        final_total += compute(current_problem_nums, current_op)

    print(f"Final Grand Total: {final_total}")