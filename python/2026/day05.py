import math

x = oct(123)


def to_octal(val):
    return oct(val)[2:]


print(to_octal(123))
print(x[2:])

def append_digit(val, a):
    if val == 0:
        return a
    return int(f"{val}{a}")

def multiply(val, a):
    return val * a


def devide(val, a):
    return val // a

def replace_digs(val, a, b):
    replaced = str(val).replace(str(a), str(a))
    return int(replaced)


def replace(a, b):
    pass


def bksp(value):
    string_value = str(value)
    if len(string_value) <= 1:
        return 0
    return int(string_value[:-1])

print(devide(16, 7))
