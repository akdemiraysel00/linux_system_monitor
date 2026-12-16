def bytes_to_gib(value):
    return round(value / (1024 ** 3), 2)


def bytes_to_mib(value):
    return round(value / (1024 ** 2), 2)


def bytes_to_kib(value):
    return round(value / 1024, 2)
