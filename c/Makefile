CC      = clang
CFLAGS  = -std=c17 -O1 -g -Wall -Wextra -fsanitize=address,undefined -Icommon
HELPERS = common/helpers.c

run: build/$(YEAR)/day$(DAY)
	./build/$(YEAR)/day$(DAY)

clean:
	rm -rf build

.PHONY: run clean
