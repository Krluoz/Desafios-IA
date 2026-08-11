def eliminar_duplicados(lista):
    return list(dict.fromkeys(lista))

numeros = ["ana", "ana"]
unicos = eliminar_duplicados(numeros)
print(unicos)