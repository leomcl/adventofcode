# so if len of id is odd its valid
# if even we must check by..
# getting first half and comparing it to the second
# if first half == second half its invalid


def if_id_is_invalid_part1(id):
    id_str = str(id)
    length = len(id_str)

    if length % 2 != 0:
        return False

    half = length // 2
    first = id_str[:half]
    second = id_str[half:]

    print(f"first: {first}, second: {second}")

    if first == second:
        return True


# 123123123
def is_id_is_invalid_part2(id):
    n = len(str(id))
    s_id = str(id)
    for i in range(1, (n // 2) + 1):
    
        if n % i == 0:
            pattern = s_id[:i]
            multiplier = n // i
        
            if pattern * multiplier == s_id:
                return True

# range is a string 10-15
# so need to get the two numbers and turn to ints
# then loop over that range

def main(ranges):
    ans = 0
    for id_range in ranges:
        start = int(id_range.split('-')[0])
        end = int(id_range.split('-')[1])

        for id in range(start, end + 1):
            if is_id_is_invalid_part2(id):
                ans += id 
                print(f"invalid id found: {id} in range {id_range}")
    
    return ans

def get_input():
    with open('input.csv', 'r') as file:
        data_array = file.read().strip().split(',')

    return data_array

if __name__ == "__main__":
    data = get_input()
    ans = main(data)
    print(ans)



