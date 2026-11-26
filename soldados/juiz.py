"""O juiz: o jogo de tras para frente, sem pagoda nenhuma.

Comeca com um soldado so no alvo `(0, k)` e desfaz pulos: um soldado em `c`
volta para `a`, e o soldado pulado reaparece em `b`, com `a` e `b` vazios.
Cada volta acrescenta um soldado. Depois de `m` voltas ha `m + 1` soldados,
e se todos estao na linha 0 ou abaixo, achou-se uma formacao que chega.

Como as voltas de cada nivel sao TODAS geradas, o primeiro nivel em que
aparece uma formacao inteira abaixo da linha e o minimo, provado sem
nenhuma desigualdade, e as formacoes desse nivel sao todas as minimas.

O preco e o tamanho: nada limita para onde os soldados voltam. Chega ate a
linha 3 (oito soldados, sete voltas) e para por ai.
"""

from .nucleo import DIRECOES


def voltas(formacao):
    s = formacao
    for c in s:
        for dx, dy in DIRECOES:
            b = (c[0] - dx, c[1] - dy)
            a = (c[0] - 2 * dx, c[1] - 2 * dy)
            if a not in s and b not in s:
                yield frozenset(s - {c} | {a, b})


def abaixo_da_linha(formacao):
    return all(y <= 0 for _, y in formacao)


def minimas(k, maximo=8):
    """`(soldados, formacoes, tamanhos dos niveis)` para a linha `k`.

    Devolve None nas formacoes se nenhuma aparece com ate `maximo` soldados.
    """
    nivel = {frozenset({(0, k)})}
    tamanhos = [1]
    for soldados in range(1, maximo + 1):
        achadas = [f for f in nivel if abaixo_da_linha(f)]
        if achadas:
            return soldados, sorted(tuple(sorted(f)) for f in achadas), tamanhos
        if soldados == maximo:
            break
        proximo = set()
        for f in nivel:
            proximo.update(voltas(f))
        nivel = proximo
        tamanhos.append(len(nivel))
    return None, None, tamanhos
