"""A busca que achou a formacao de 20: de tras para frente, com duas podas.

Comeca com um soldado no alvo `(0, k)` e desfaz pulos, como o `juiz`, mas
para na primeira formacao de `n` soldados toda abaixo da linha, e poda com
duas contas que nunca cortam uma formacao possivel:

- **o teto da pagoda.** Um pulo para frente nunca aumenta a soma dos pesos,
  entao desfazer um pulo nunca diminui. A formacao final tem `n` soldados
  abaixo da linha, e a soma dela e no maximo a das `n` melhores casas. Se a
  soma ja passou disso, nao ha volta.
- **o custo por altura.** Um soldado na altura `h` precisa de pelo menos
  `N(h) - 1` voltas so para ele e os que nascem dele descerem, com `N(h)` o
  minimo da linha `h`: 2, 4 e 8 pelo `juiz`, e 19 pela cota da pagoda na
  linha 4. Os soldados acima da linha nao dividem voltas, entao os custos
  somam.

Nada acima da linha `k` e permitido: um soldado la teria chegado mais alto
que o alvo, e com menos de `N(k + 1)` soldados isso nao acontece.

Leva uns quatro minutos para `k = 4`, e por isso so roda no medidor.
"""

import sys

from .nucleo import OMEGA
from .pagoda import soma_das_melhores

CUSTO_POR_ALTURA = {1: 1, 2: 3, 3: 7, 4: 18}


def primeira(k, n):
    """`(formacao ou None, nos visitados)`."""
    teto = float(soma_das_melhores(k, n)) + 1e-9
    # A ordem dos lances muda o tempo ate a primeira formacao, e nao o que e
    # possivel. Esta e a da rodada que achou a formacao guardada em
    # `medidas.FORMACAO_20`: primeiro o pulo que veio de baixo.
    ordem = ((0, 1), (1, 0), (-1, 0), (0, -1))

    def peso(c):
        return OMEGA ** (abs(c[0]) + abs(k - c[1]))

    vistas = set()
    nos = [0]

    def custo(f):
        return sum(CUSTO_POR_ALTURA[y] for _, y in f if y > 0)

    def anda(f, soma):
        nos[0] += 1
        resta = n - len(f)
        if custo(f) > resta:
            return None
        if resta == 0:
            return f if all(y <= 0 for _, y in f) else None
        if f in vistas:
            return None
        vistas.add(f)
        for c in sorted(f, key=lambda p: -p[1]):
            for dx, dy in ordem:
                b = (c[0] - dx, c[1] - dy)
                a = (c[0] - 2 * dx, c[1] - 2 * dy)
                if a in f or b in f or a[1] > k or b[1] > k:
                    continue
                s = soma - peso(c) + peso(a) + peso(b)
                if s > teto:
                    continue
                achada = anda(f - {c} | {a, b}, s)
                if achada:
                    return achada
        return None

    limite = sys.getrecursionlimit()
    sys.setrecursionlimit(max(limite, 10000))
    try:
        achada = anda(frozenset({(0, k)}), 1.0)
    finally:
        sys.setrecursionlimit(limite)
    return (tuple(sorted(achada)) if achada else None), nos[0]
