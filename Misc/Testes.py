from array import array

def ordena(array):
    tamanho_da_array = len(array)
    if tamanho_da_array > 0:
        quick_sort(array, 0, tamanho_da_array - 1)

def quick_sort(array, inicio, tam):
    if inicio > tam:
        return
    anterior = inicio
    posterior = tam
    pivo = array[inicio]

    while anterior < posterior:
        while anterior < posterior and array[posterior] > pivo:
            posterior = posterior - 1

        if anterior < posterior:
            array[anterior] = array[posterior]
            anterior = anterior + 1

        while anterior < posterior and array[anterior] <= pivo:
            anterior = anterior + 1

        if anterior < posterior:
            array[posterior] = array[anterior]
            posterior = posterior - 1

        array[anterior] = pivo

    quick_sort(array, inicio, anterior - 1)
    quick_sort(array, anterior + 1, tam)

def main():
    array_de_alunos = [1, 3, 6, 4, 1 ,2]

    ordena(array_de_alunos)

    for nome in array_de_alunos:
        print(nome)

if __name__ == "__main__":
    main()