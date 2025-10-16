def pesquisa_sequencial(lista, valor):
    for i, v in enumerate(lista):
        if v == valor:
            return i
    return -1
