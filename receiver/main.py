def add(a, b):
    return a + b

print(add(2, 5))


def write(filename, contents):
    with open(filename, "w+") as file:
        file.write(contents)

    return "created"
