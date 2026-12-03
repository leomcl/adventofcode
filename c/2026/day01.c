#include <stdio.h>
#include <stdlib.h>

#include "helpers.h"

int main(void) {
    char *input = read_file("../inputs/2026/day01.txt");
    size_t n;
    char **lines = split_lines(input, &n);

    printf("read %zu lines\n", n);

    free(lines);
    free(input);
    return 0;
}
