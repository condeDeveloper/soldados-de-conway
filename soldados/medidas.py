"""As tabelas do README.

Tres caminhos, e o que cada um mede:

- a pagoda exata (`pagoda.py`): a cota de cada linha e as formacoes
  candidatas;
- a busca para frente (`nucleo.py`): quais candidatas chegam;
- o jogo de tras para frente sem pagoda (`juiz.py`): o minimo e todas as
  formacoes minimas das linhas 1 a 3, sem nenhuma desigualdade.
"""

from functools import lru_cache

from . import juiz
from .nucleo import Resolvedor
from .pagoda import UM, candidatas, cota, distancia_maxima, soma_das_melhores, soma_infinita

# Uma formacao de 20 soldados que leva um deles a (0, 4), achada pela busca de
# tras para frente (`reversa.py`, uns 4 min, so no medidor) e conferida pela
# bateria jogando para frente, pulo a pulo.
FORMACAO_20 = ((-2, -2), (-2, -1), (-2, 0), (-1, -2), (-1, -1), (-1, 0), (0, -3), (0, -2), (0, -1), (0, 0),
               (1, -2), (1, -1), (1, 0), (2, -3), (2, -2), (2, -1), (2, 0), (3, -1), (3, 0), (4, 0))


@lru_cache(maxsize=None)
def minimas_sem_pagoda(k):
    """`(soldados, formacoes, tamanhos dos niveis)` pelo jogo de tras para frente."""
    return juiz.minimas(k)


def cotas(ate=5):
    """`(k, cota, soma das melhores no limite e exata?)`; cota None = nenhum numero basta."""
    saida = []
    for k in range(1, ate + 1):
        c = cota(k)
        exata = None if c is None else (soma_das_melhores(k, c) - UM).sinal() == 0
        saida.append((k, c, exata))
    return saida


@lru_cache(maxsize=None)
def candidatas_que_chegam(k, n):
    """`(distancia maxima provada, candidatas, quantas chegam, nos da busca)`."""
    d = distancia_maxima(k, n)
    cs = candidatas(k, n)
    r = Resolvedor(k)
    chegam = [c for c in cs if r.chega(c)]
    return d, len(cs), len(chegam), r.nos


def linha_cinco(ns=(10, 100, 1000)):
    """Quanto falta para 1 com as `n` melhores casas da linha 5, e a soma infinita."""
    falta = [(n, float(UM - soma_das_melhores(5, n))) for n in ns]
    s = soma_infinita(5)
    return falta, (s.a, s.b)
