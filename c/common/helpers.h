#ifndef HELPERS_H
#define HELPERS_H

#include <stddef.h>

/* Read a whole file into a heap string. Caller frees. Exits on failure. */
char *read_file(const char *path);

/* Split s in place on '\n' (blank lines dropped). Returns a heap array of
 * pointers into s; *count is set to the number of lines. Caller frees the array. */
char **split_lines(char *s, size_t *count);

#endif
