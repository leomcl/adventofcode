def to_octal(val):
    return int(oct(val)[2:])


def append_digit(val, a):
    if val == 0:
        return a
    return int(f"{val}{a}")


def multiply(val, a):
    return val * a


def divide(val, a):
    return val // a


def replace_digs(val, a, b):
    replaced = str(val).replace(str(a), str(b))
    return int(replaced)


def bksp(value):
    string_value = str(value)
    if len(string_value) <= 1:
        return 0
    return int(string_value[:-1])


buttons = "[oct] [bksp] [0->2] [*7] [9] [/2] [8] [1->9] [*5]"


def get_total():
    reachable = {0}
    frontier = {0}

    while frontier:
        found_numbers = set()

        for val in frontier:
            results = [
                to_octal(val),
                bksp(val),
                replace_digs(val, 0, 2),
                multiply(val, 7),
                append_digit(val, 9),
                divide(val, 2),
                append_digit(val, 8),
                replace_digs(val, 1, 9),
                multiply(val, 5),
            ]
            for nxt in results:
                if nxt <= 9999 and nxt not in reachable:
                    found_numbers.add(nxt)

        reachable.update(found_numbers)
        frontier = found_numbers

    return sum(reachable)


print(get_total())

