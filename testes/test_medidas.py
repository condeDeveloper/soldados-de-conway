"""Os numeros do README, presos. Todos sairam do medidor antes de entrar aqui."""

from soldados.medidas import FORMACAO_20, candidatas_que_chegam, cotas, linha_cinco
from soldados.nucleo import Resolvedor, distancia, pula, pulos
from soldados.pagoda import UM, Raiz5, potencia


def test_cotas():
    assert cotas() == [(1, 2, True), (2, 4, False), (3, 8, False), (4, 19, True), (5, None, None)]


def test_linha_quatro_com_dezenove():
    assert candidatas_que_chegam(4, 19) == (8, 84, 0, 209848)


def test_candidatas_das_linhas_um_a_tres():
    assert [candidatas_que_chegam(k, n)[:3] for k, n in ((1, 2), (2, 4), (3, 8))] == [
        (2, 3, 1), (4, 16, 2), (6, 75, 3)]


def test_linha_cinco():
    falta, soma = linha_cinco()
    assert soma == (1, 0)
    assert [round(f, 6) for _, f in falta] == [0.54915, 0.046518, 4e-06]


def test_formacao_de_vinte_tem_vinte_abaixo_da_linha():
    assert len(FORMACAO_20) == 20
    assert len(set(FORMACAO_20)) == 20
    assert all(y <= 0 for _, y in FORMACAO_20)


def test_formacao_de_vinte_chega_pulo_a_pulo():
    seq = Resolvedor(4).sequencia(FORMACAO_20)
    assert len(seq) == 19
    f = frozenset(FORMACAO_20)
    for a, b, c in seq:
        assert (a, b, c) in pulos(f)          # cada pulo e legal na mesa daquele momento
        f = pula(f, a, b, c)
    assert (0, 4) in f


def test_formacao_de_vinte_usa_uma_casa_a_distancia_nove():
    ds = sorted(distancia(c, 4) for c in FORMACAO_20)
    assert ds.count(9) == 1
    assert max(ds) == 9


def test_formacao_de_vinte_nao_tem_folga_na_pagoda():
    s = Raiz5(0)
    for c in FORMACAO_20:
        s = s + potencia(distancia(c, 4))
    assert (s - UM).sinal() == 0


def test_o_espelho_tambem_chega():
    assert Resolvedor(4).chega({(-x, y) for x, y in FORMACAO_20})
