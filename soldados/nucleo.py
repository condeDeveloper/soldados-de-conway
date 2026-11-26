"""Os soldados de Conway jogados para frente.

Um tabuleiro sem fim. Os soldados comecam todos na linha 0 ou abaixo dela. Um
soldado pula um vizinho na horizontal ou na vertical e cai na casa vazia logo
depois; o vizinho pulado sai. A pergunta: quantos soldados, no minimo, levam
um deles ate a linha `k`?

Aqui o alvo e sempre a casa `(0, k)`. Chegar na linha `k` em outra coluna e a
mesma coisa transladada, entao contar com o alvo fixo conta cada formacao
uma vez.

A busca usa a pagoda de Conway so como PODA: o peso de uma casa e
`omega^d`, com `omega = 1/phi` e `d` a distancia ate o alvo. Um pulo nunca
aumenta a soma dos pesos (porque `omega^2 + omega = 1`), e no fim ha um
soldado no alvo, que pesa 1. Entao uma posicao com soma menor que 1 esta
morta. O juiz que PROVA o minimo, sem pagoda, esta em `juiz.py`.
"""

from math import sqrt

OMEGA = (sqrt(5) - 1) / 2
DIRECOES = ((1, 0), (-1, 0), (0, 1), (0, -1))
FOLGA = 1e-9   # a soma em ponto flutuante so mata com margem


def distancia(casa, k):
    x, y = casa
    return abs(x) + abs(k - y)


def peso(casa, k):
    return OMEGA ** distancia(casa, k)


def pulos(formacao):
    """Cada pulo possivel, como `(de, sobre, para)`."""
    s = formacao if isinstance(formacao, (set, frozenset)) else set(formacao)
    saida = []
    for a in s:
        for dx, dy in DIRECOES:
            b = (a[0] + dx, a[1] + dy)
            if b in s:
                c = (a[0] + 2 * dx, a[1] + 2 * dy)
                if c not in s:
                    saida.append((a, b, c))
    return saida


def pula(formacao, a, b, c):
    return frozenset(formacao - {a, b} | {c})


class Resolvedor:
    """Decide se uma formacao leva um soldado ate `(0, k)`.

    Guarda as posicoes mortas entre uma formacao e outra: uma posicao que nao
    chega ao alvo nao chega venha de onde vier, e as formacoes candidatas
    se cruzam muito.
    """

    def __init__(self, k):
        self.k = k
        self.alvo = (0, k)
        self.mortas = set()
        self.nos = 0

    def _pagoda(self, formacao):
        return sum(OMEGA ** (abs(x) + abs(self.k - y)) for x, y in formacao)

    def chega(self, formacao):
        f = frozenset(formacao)
        return self._busca(f, self._pagoda(f))

    def _busca(self, f, soma):
        if self.alvo in f:
            return True
        if f in self.mortas:
            return False
        self.nos += 1
        if soma < 1 - FOLGA:
            self.mortas.add(f)
            return False
        k = self.k
        for a, b, c in pulos(f):
            nova = soma - OMEGA ** distancia(a, k) - OMEGA ** distancia(b, k) + OMEGA ** distancia(c, k)
            if nova < 1 - FOLGA:
                continue
            if self._busca(pula(f, a, b, c), nova):
                return True
        self.mortas.add(f)
        return False

    def sequencia(self, formacao):
        """Os pulos que levam ao alvo, ou None. Para mostrar, nao para contar."""
        f = frozenset(formacao)
        caminho = []

        def anda(f):
            if self.alvo in f:
                return True
            for a, b, c in pulos(f):
                g = pula(f, a, b, c)
                if self._busca(g, self._pagoda(g)):
                    caminho.append((a, b, c))
                    return anda(g)
            return False

        return caminho if anda(f) else None
