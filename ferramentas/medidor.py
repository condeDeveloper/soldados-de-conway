"""Medidor: as tabelas do README em markdown.

    python ferramentas/medidor.py          tudo, uns 30 s
    python ferramentas/medidor.py --vinte  e a linha 4 com 20: a busca de tras
                                           para frente e as 1.008 candidatas das
                                           25 casas mais perto (uns 8 min)
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from soldados.nucleo import Resolvedor  # noqa: E402
from soldados.pagoda import candidatas  # noqa: E402
from soldados.reversa import primeira  # noqa: E402
from soldados.medidas import (  # noqa: E402
    candidatas_que_chegam,
    cotas,
    linha_cinco,
    minimas_sem_pagoda,
)


def main():
    t0 = time.time()

    print('## Cotas da pagoda')
    print()
    print('| linha | cota | as melhores somam exatamente 1 |')
    print('|---|---|---|')
    for k, c, exata in cotas():
        print('| %d | %s | %s |' % (k, '-' if c is None else c, '-' if exata is None else ('sim' if exata else 'nao')))

    print()
    print('## Candidatas jogadas para frente')
    print()
    print('| linha | soldados | distancia maxima provada | candidatas | chegam | nos da busca |')
    print('|---|---|---|---|---|---|')
    for k, n in ((1, 2), (2, 4), (3, 8), (4, 19)):
        d, total, chegam, nos = candidatas_que_chegam(k, n)
        print('| %d | %d | %d | %d | %d | %d |' % (k, n, d, total, chegam, nos))

    print()
    print('## O jogo de tras para frente, sem pagoda')
    print()
    print('| linha | minimo | formacoes minimas | formacoes por nivel |')
    print('|---|---|---|---|')
    for k in (1, 2, 3):
        n, fs, niveis = minimas_sem_pagoda(k)
        print('| %d | %d | %d | %s |' % (k, n, len(fs), ', '.join(map(str, niveis))))

    print()
    print('## Linha 5')
    print()
    falta, (a, b) = linha_cinco()
    print('soma de todas as casas: %s + %s raiz(5)' % (a, b))
    for n, f in falta:
        print('as %d melhores casas ficam a %.6g de 1' % (n, f))

    if '--vinte' in sys.argv:
        print()
        print('## Linha 4 com 20')
        print()
        t1 = time.time()
        f, nos = primeira(4, 20)
        print('busca de tras para frente: %d nos, %.0f s' % (nos, time.time() - t1))
        print('formacao: %s' % (f,))
        t1 = time.time()
        perto = candidatas(4, 20, ate=8)
        r = Resolvedor(4)
        chegam = sum(1 for c in perto if r.chega(c))
        print('candidatas de 20 nas 25 casas mais perto: %d, chegam %d (%.0f s)'
              % (len(perto), chegam, time.time() - t1))

    print()
    print('medido em %.1f s' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
