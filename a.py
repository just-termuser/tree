import os
import sys

if len(sys.argv) > 1:
    try:
        max_l = int(sys.argv[1])
    except ValueError:
        print("ошибка: глубина должна быть числом!")
        sys.exit(1)
else:
    max_l = 0


def print_tree(directory_path, curr_l=0, max_l=0):
    if curr_l > max_l:
        return

    try:
        items = os.listdir(directory_path)

    except PermissionError:
        return

    for item in items:
        spaces = "    " * curr_l + "|-- "
        print(spaces + item)
        full_path = os.path.join(directory_path, item)
        if os.path.isdir(full_path):
            print_tree(full_path, curr_l + 1, max_l)


print(".")
print_tree(".", curr_l=0, max_l=max_l)
