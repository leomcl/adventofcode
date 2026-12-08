seed = "qkftmdcw"

def get_seed(seed, password_start, password_length, n=1):
    min_seed_length = password_start + password_length - 1

    if len(seed) >= min_seed_length:
        return seed

    start = n - 1
    chars_to_reverse = seed[start : start + n]

    if not chars_to_reverse:
        return seed

    seed = seed + chars_to_reverse[::-1]
    return get_seed(seed, password_start, password_length, n + 1)


PASSWORD_START = 1000000000000001485
PASSWORD_LENGTH = 16
seed = get_seed(seed, PASSWORD_START, PASSWORD_LENGTH)
password = seed[PASSWORD_START - 1: PASSWORD_START - 1 + PASSWORD_LENGTH]
print(password)
