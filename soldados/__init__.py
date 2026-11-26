"""Os soldados de Conway: pagoda exata, busca para frente e o jogo de tras para frente."""

from .juiz import minimas
from .nucleo import OMEGA, Resolvedor, pula, pulos
from .pagoda import candidatas, cota, soma_das_melhores, soma_infinita
from .reversa import primeira

__all__ = ["OMEGA", "Resolvedor", "candidatas", "cota", "minimas", "primeira",
           "pula", "pulos", "soma_das_melhores", "soma_infinita"]
