def read_numbers(filepath):
    with open(filepath, "r") as f:
        return [int(line) for line in f if line.strip()]

def read_grid(filename="input.txt"):
    with open(filename, "r") as f:
        return [list(line.strip()) for line in f if line.strip()]
