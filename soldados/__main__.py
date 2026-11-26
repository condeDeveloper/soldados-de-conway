"""Linha de comando.

    python -m soldados              cotas, minimos e a linha 5
    python -m soldados 3            as formacoes minimas da linha 3, desenhadas
"""

import sys

from .medidas import candidatas_que_chegam, cotas, linha_cinco, minimas_sem_pagoda
from .nucleo import Resolvedor


def desenha(formacao, k):
    xs = [x for x, _ in formacao]
    ys = [y for _, y in formacao]
    x0, x1 = min(xs + [0]) - 1, max(xs + [0]) + 1
    linhas = []
    for y in range(k, min(ys) - 1, -1):
        linha = ''
        for x in range(x0, x1 + 1):
            if (x, y) in formacao:
                linha += 'o'
            elif (x, y) == (0, k):
                linha += '*'
            else:
                linha += '.' if y <= 0 else ' '
        linhas.append('   ' + linha + ('   <- linha 0' if y == 0 else ''))
    return '\n'.join(linhas)


def formacoes(k):
    n, fs, _ = minimas_sem_pagoda(k)
    print('linha %d: %d soldados, %d formacoes minimas' % (k, n, len(fs)))
    for f in fs:
        print(desenha(set(f), k))
        seq = Resolvedor(k).sequencia(f)
        print('   %d pulos' % len(seq))
        print()


def tudo():
    print('cota da pagoda (menos soldados que isso nunca chegam):')
    for k, c, exata in cotas():
        if c is None:
            print('   linha %d: nenhum numero de soldados basta' % k)
        else:
            print('   linha %d: %d%s' % (k, c, ' (as melhores casas somam EXATAMENTE 1)' if exata else ''))
    print()
    for k, n in ((1, 2), (2, 4), (3, 8), (4, 19)):
        d, total, chegam, nos = candidatas_que_chegam(k, n)
        print('linha %d com %d: %d candidatas ate a distancia %d, %d chegam' % (k, n, total, d, chegam))
    print()
    falta, _ = linha_cinco()
    for n, f in falta:
        print('linha 5: as %d melhores casas ficam a %.3g de 1' % (n, f))


def main():
    args = sys.argv[1:]
    if args and args[0].isdigit() and int(args[0]) in (1, 2, 3):
        formacoes(int(args[0]))
    else:
        tudo()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
