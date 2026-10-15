import tabulate


def table(data, headers):
    return tabulate.tabulate(data, headers=headers)