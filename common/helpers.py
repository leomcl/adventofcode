def read_numbers(filepath):
    with open(filepath, "r") as f:
        return [int(line) for line in f if line.strip()]
