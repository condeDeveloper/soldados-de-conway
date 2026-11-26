"""A pagoda de Conway em conta exata.

Os pesos sao `omega^d` com `omega = (raiz(5) - 1) / 2`. Para nao depender de
ponto flutuante, todo numero aqui e `a + b raiz(5)` com `a` e `b` racionais,
e a comparacao com 1 e decidida por sinais e quadrados.

Na linha 0 e abaixo, com o alvo na linha `k`, ha `2(d - k) + 1` casas a
distancia `d`, para todo `d >= k`. Isso da duas coisas:

- **a cota**: o menor `n` tal que as `n` casas mais pesadas somam 1 ou mais.
  Com menos soldados que isso, nenhuma formacao tem pagoda 1, e nenhuma
  chega;
- **as candidatas**: as formacoes de `n` casas cuja soma chega a 1. So
  essas precisam ser jogadas.
"""

from fractions import Fraction

from .nucleo import OMEGA


class Raiz5:
    """`a + b raiz(5)`, exato."""

    __slots__ = ('a', 'b')

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, o):
        return Raiz5(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return Raiz5(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        return Raiz5(self.a * o.a + 5 * self.b * o.b, self.a * o.b + self.b * o.a)

    def sinal(self):
        a, b = self.a, self.b
        if a >= 0 and b >= 0:
            return 0 if a == 0 and b == 0 else 1
        if a <= 0 and b <= 0:
            return -1
        # sinais opostos: compara a^2 com 5 b^2
        if a > 0:
            return 1 if a * a > 5 * b * b else -1
        return 1 if 5 * b * b > a * a else -1

    def __float__(self):
        return float(self.a) + float(self.b) * 5 ** 0.5


UM = Raiz5(1)
W = Raiz5(Fraction(-1, 2), Fraction(1, 2))


def potencia(d):
    r = UM
    for _ in range(d):
        r = r * W
    return r


def casas_por_distancia(k, d):
    return 2 * (d - k) + 1 if d >= k else 0


def casas(k, ate):
    """As casas da linha 0 para baixo, da mais pesada para a mais leve."""
    saida = []
    for d in range(k, ate + 1):
        for t in range(k, d + 1):
            y = k - t
            r = d - t
            if r == 0:
                saida.append((0, y))
            else:
                saida.append((-r, y))
                saida.append((r, y))
    return saida


def soma_das_melhores(k, n):
    """A soma exata das `n` casas mais pesadas."""
    s = Raiz5(0)
    d = k
    faltam = n
    while faltam:
        m = min(faltam, casas_por_distancia(k, d))
        s = s + potencia(d) * Raiz5(m)
        faltam -= m
        d += 1
    return s


def cota(k, teto=500):
    """O menor numero de soldados que a pagoda nao proibe, ou None ate `teto`."""
    s = Raiz5(0)
    n = 0
    d = k
    while n < teto:
        p = potencia(d)
        for _ in range(casas_por_distancia(k, d)):
            s = s + p
            n += 1
            if (s - UM).sinal() >= 0:
                return n
        d += 1
    return None


def soma_infinita(k):
    """A soma de TODAS as casas da linha 0 para baixo, exata.

    Soma de `(2t + 1) omega^(k + t)` para `t >= 0`, que da
    `omega^k (1 + omega) / (1 - omega)^2`. Para `k = 5` sai exatamente 1: so
    infinitos soldados alcancariam a pagoda do alvo.
    """
    um_menos = UM - W
    num = potencia(k) * (UM + W)
    den = um_menos * um_menos
    conj = Raiz5(den.a, -den.b)
    norma = (den * conj).a
    q = num * conj
    return Raiz5(q.a / norma, q.b / norma)


def distancia_maxima(k, n):
    """Ate que distancia uma casa pode estar numa candidata de `n` soldados.

    Se as `n - 1` melhores mais uma casa a distancia `D + 1` ja nao chegam a
    1, nenhuma candidata usa casa alem de `D`. Devolve None se as `n - 1`
    melhores ja chegam a 1 (ai qualquer casa serve e a lista nao termina).
    """
    base = soma_das_melhores(k, n - 1)
    if (base - UM).sinal() >= 0:
        return None
    d = k
    while (base + potencia(d + 1) - UM).sinal() >= 0:
        d += 1
    return d


def candidatas(k, n, ate=None):
    """Todas as formacoes de `n` casas com pagoda >= 1.

    Sem `ate`, usa a distancia maxima provada; com `ate`, so casas ate ali.
    """
    if ate is None:
        ate = distancia_maxima(k, n)
        if ate is None:
            raise ValueError('a lista de candidatas de %d soldados nao termina' % n)
    cs = casas(k, ate)
    pf = [OMEGA ** (abs(x) + abs(k - y)) for x, y in cs]
    exatos = {}
    saida = []
    escolha = []

    def exato(c):
        d = abs(c[0]) + abs(k - c[1])
        if d not in exatos:
            exatos[d] = potencia(d)
        return exatos[d]

    def rec(i, faltam, soma):
        if faltam == 0:
            if soma > 1 - 1e-9:
                s = Raiz5(0)
                for c in escolha:
                    s = s + exato(c)
                if (s - UM).sinal() >= 0:
                    saida.append(tuple(escolha))
            return
        if len(cs) - i < faltam:
            return
        if soma + faltam * pf[i] < 1 - 1e-9:
            return
        escolha.append(cs[i])
        rec(i + 1, faltam - 1, soma + pf[i])
        escolha.pop()
        rec(i + 1, faltam, soma)

    rec(0, n, 0.0)
    return saida
