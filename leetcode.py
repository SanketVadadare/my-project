def all(iterable):
    for element in iterable:
        if not element:
            return False
    return True

print(all([1, 2, 3]))# True


