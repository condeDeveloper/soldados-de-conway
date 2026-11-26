"""A pagoda em conta exata."""

from fractions import Fraction

import pytest

from soldados.pagoda import (
    UM,
    Raiz5,
    W,
    candidatas,
    casas,
    cota,
    distancia_maxima,
    potencia,
    soma_das_melhores,
    soma_infinita,
)


def test_omega_ao_quadrado_mais_omega_e_um():
    assert ((W * W + W) - UM).sinal() == 0


def test_sinal_de_casos_conhecidos():
    assert Raiz5(0, 1).sinal() == 1               # raiz de 5
    assert Raiz5(-2, 1).sinal() == 1              # raiz de 5 - 2 > 0
    assert Raiz5(-3, 1).sinal() == -1             # raiz de 5 - 3 < 0
    assert Raiz5(Fraction(9, 4), -1).sinal() == 1  # 2,25 > raiz de 5


def test_potencia_bate_com_o_ponto_flutuante():
    for d in range(12):
        assert abs(float(potencia(d)) - ((5 ** 0.5 - 1) / 2) ** d) < 1e-12


def test_casas_por_distancia():
    cs = casas(1, 3)
    assert cs[0] == (0, 0)
    assert len(cs) == 1 + 3 + 5


def test_cotas():
    assert [cota(k) for k in (1, 2, 3, 4)] == [2, 4, 8, 19]


def test_linha_cinco_nao_tem_cota():
    assert cota(5) is None


def test_soma_infinita_da_linha_cinco_e_exatamente_um():
    s = soma_infinita(5)
    assert (s.a, s.b) == (1, 0)


def test_dezenove_melhores_da_linha_quatro_somam_exatamente_um():
    assert (soma_das_melhores(4, 19) - UM).sinal() == 0
    assert (soma_das_melhores(4, 18) - UM).sinal() == -1


def test_distancia_maxima_das_candidatas():
    assert [distancia_maxima(k, cota(k)) for k in (1, 2, 3, 4)] == [2, 4, 6, 8]


def test_candidatas_de_um_a_mais_nao_terminam():
    with pytest.raises(ValueError):
        candidatas(4, 20)


def test_numero_de_candidatas():
    assert [len(candidatas(k, cota(k))) for k in (1, 2, 3)] == [3, 16, 75]
