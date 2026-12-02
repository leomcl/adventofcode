def crack (input, position):
    zeros = 0
    for movment in input:
        direction = movment[0]
        amount = int(movment[1:])
        
        start = position // 100

        if direction == 'L':
            # turn left
            position = position - amount
        elif direction == 'R':
            # turn right
            position = position + amount
    
        end = position // 100
        zeros += abs(start - end)

    print(zeros)

def crack_part_2(input_lines, position):
    total_zeros = 0
    
    for movement in input_lines:
        direction = movement[0]
        amount = int(movement[1:])
        
        if direction == 'R':
            dist_to_zero = (100 - position) % 100
            if dist_to_zero == 0:
                dist_to_zero = 100
            
            if amount >= dist_to_zero:
                total_zeros += 1
                
                remaining_steps = amount - dist_to_zero
                
                total_zeros += remaining_steps // 100
                
            position = (position + amount) % 100

        elif direction == 'L':
            dist_to_zero = position
            if dist_to_zero == 0:
                dist_to_zero = 100
                
            if amount >= dist_to_zero:
                total_zeros += 1
                remaining_steps = amount - dist_to_zero
                total_zeros += remaining_steps // 100
            
            position = (position - amount) % 100

    print(total_zeros)

def get_input():
    file = open('input.csv', 'r')
    lines = file.readlines()
    file.close()
    clean_data = [item.strip() for item in lines]

    return clean_data

if __name__ == "__main__":
    input = get_input()
    crack_part_2(input, 50)