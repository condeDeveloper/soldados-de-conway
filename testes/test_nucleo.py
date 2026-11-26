"""Pulos, pesos e a busca para frente em casos de cabeca."""

from soldados.nucleo import OMEGA, Resolvedor, distancia, pula, pulos


def test_omega_e_a_razao_de_ouro_invertida():
    assert abs(OMEGA * OMEGA + OMEGA - 1) < 1e-15


def test_distancia_ate_o_alvo():
    assert distancia((0, 0), 3) == 3
    assert distancia((2, -1), 3) == 6


def test_pulos_de_dois_soldados_em_coluna():
    f = frozenset({(0, 0), (0, -1)})
    assert sorted(pulos(f)) == [((0, -1), (0, 0), (0, 1)), ((0, 0), (0, -1), (0, -2))]


def test_pulo_tira_o_pulado():
    f = frozenset({(0, 0), (0, -1)})
    assert pula(f, (0, -1), (0, 0), (0, 1)) == frozenset({(0, 1)})


def test_dois_soldados_chegam_na_linha_um():
    assert Resolvedor(1).chega({(0, 0), (0, -1)})


def test_dois_soldados_deitados_nao_chegam():
    assert not Resolvedor(1).chega({(0, 0), (1, 0)})


def test_quatro_chegam_na_linha_dois():
    assert Resolvedor(2).chega({(0, 0), (0, -1), (1, 0), (2, 0)})


def test_sequencia_mostra_os_pulos():
    seq = Resolvedor(2).sequencia({(0, 0), (0, -1), (1, 0), (2, 0)})
    assert len(seq) == 3
    assert seq[-1][2] == (0, 2)
