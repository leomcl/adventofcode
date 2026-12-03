#include "helpers.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *read_file(const char *path) {
  FILE *f = fopen(path, "rb");
  if (!f) {
    perror(path);
    exit(1);
  }
  fseek(f, 0, SEEK_END);
  long size = ftell(f);
  fseek(f, 0, SEEK_SET);

  char *buf = malloc((size_t)size + 1);
  if (!buf || fread(buf, 1, (size_t)size, f) != (size_t)size) {
    fprintf(stderr, "failed to read %s\n", path);
    exit(1);
  }
  buf[size] = '\0';
  fclose(f);
  return buf;
}

char **split_lines(char *s, size_t *count) {
  size_t cap = 16, n = 0;
  char **lines = malloc(cap * sizeof *lines);
  char *save = NULL;
  for (char *tok = strtok_r(s, "\n", &save); tok;
       tok = strtok_r(NULL, "\n", &save)) {
    if (n == cap) {
      cap *= 2;
      lines = realloc(lines, cap * sizeof *lines);
    }
    lines[n++] = tok;
  }
  *count = n;
  return lines;
}
