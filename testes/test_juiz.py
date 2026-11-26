"""O jogo de tras para frente, sem pagoda, contra a busca para frente com pagoda."""

from soldados.juiz import abaixo_da_linha, minimas, voltas
from soldados.medidas import candidatas_que_chegam, minimas_sem_pagoda
from soldados.nucleo import Resolvedor
from soldados.pagoda import candidatas, cota


def test_uma_volta_do_alvo_da_quatro_formacoes():
    assert len(list(voltas(frozenset({(0, 1)})))) == 4


def test_abaixo_da_linha():
    assert abaixo_da_linha({(0, 0), (3, -2)})
    assert not abaixo_da_linha({(0, 1)})


def test_minimos_sem_pagoda():
    assert [minimas(k)[0] for k in (1, 2)] == [2, 4]


def test_niveis_da_volta_ate_a_linha_tres():
    # 800.524 formacoes de 8 soldados alcancaveis em sete voltas, sem pagoda
    assert minimas_sem_pagoda(3)[2] == [1, 4, 24, 180, 1440, 11666, 96236, 800524]


def test_minimo_da_linha_tres_sem_pagoda():
    n, formacoes, _ = minimas_sem_pagoda(3)
    assert n == 8
    assert len(formacoes) == 3


def test_os_dois_caminhos_acham_as_mesmas_formacoes():
    for k in (1, 2, 3):
        _, sem_pagoda, _ = minimas_sem_pagoda(k)
        r = Resolvedor(k)
        com_pagoda = sorted(tuple(sorted(c)) for c in candidatas(k, cota(k)) if r.chega(c))
        assert com_pagoda == sem_pagoda, k


def test_toda_formacao_minima_chega_jogando_para_frente():
    for k in (1, 2, 3):
        for f in minimas_sem_pagoda(k)[1]:
            assert Resolvedor(k).chega(f)


def test_candidatas_da_linha_tres():
    assert candidatas_que_chegam(3, 8)[:3] == (6, 75, 3)
