# soldados-de-conway

Os soldados de Conway em Python 3.10+, sem dependência nenhuma: a pagoda em conta exata, sem
ponto flutuante, a busca para frente que joga cada formação candidata, e o jogo de trás para
frente que acha os mínimos das linhas 1 a 3 sem usar a pagoda.

## O problema

Um tabuleiro sem fim, cortado por uma linha. Os soldados começam todos na linha 0 ou
abaixo. Um soldado pula um vizinho, na horizontal ou na vertical, e cai na casa vazia logo
depois; o soldado pulado sai. Quantos soldados, no mínimo, levam um deles até a linha `k`?

Conway mostrou, em 1961, que a linha 5 é impossível com qualquer número finito de soldados.
A prova usa a **pagoda**: o peso de uma casa é `omega^d`, com `omega = 1/phi` e `d` a
distância até o alvo. Como `omega² + omega = 1`, um pulo nunca aumenta a soma dos pesos, e
no fim há um soldado no alvo, que pesa 1.

## Os quatro achados

- **A pagoda prova 2, 4 e 8, e o jogo de trás para frente, sem pagoda nenhuma, chega aos
  mesmos números.** Ele desfaz pulos a partir do alvo e gera todas as formações de cada
  nível, até 800.524 formações de 8 soldados. As formações mínimas que ele acha (1, 2 e 3,
  nas linhas 1, 2 e 3) são exatamente as que a busca para frente acha entre as candidatas
  da pagoda.
- **Na linha 4, as 19 melhores casas somam exatamente 1, e nenhuma formação de 19 chega.**
  A pagoda deixa passar 84 formações de 19 soldados, todas dentro da distância 8 do alvo,
  e sem folga nenhuma: a soma de cada uma é 1 em conta exata. Jogadas para frente, nenhuma
  chega. Então o mínimo é 20, e a prova precisa das duas coisas, a conta e a busca.
- **A formação de 20 precisa de uma casa a distância 9.** Das 1.008 formações de 20
  soldados que só usam as 25 casas mais perto do alvo, nenhuma chega. A que a busca de trás
  para frente achou usa uma casa a distância 9, e a pagoda dela também é exatamente 1. Seus
  19 pulos nunca se afastam do alvo.
- **Na linha 5, a soma de todas as casas é exatamente 1.** É a forma fechada
  `omega^5 (1 + omega) / (1 - omega)²`, calculada em `Q(raiz 5)`. Qualquer número finito
  de soldados fica abaixo: as 1.000 melhores casas ainda faltam `4,05 x 10^-6`.

## A formação de 20

```
      *          <- o alvo, linha 4




   .ooooooo.     <- linha 0
   .oooooo..
   .ooooo...
   ...o.o...
```

Sete soldados na linha 0, seis na de baixo, cinco na seguinte e dois soltos na quarta. O
soldado de baixo à direita é o que fica a distância 9 do alvo. O espelho da formação também
chega, e a bateria joga os 19 pulos de novo, um por um, conferindo que cada um é legal na
mesa daquele momento.

## Cotas da pagoda

| linha | cota | as melhores casas somam exatamente 1 |
|---|---|---|
| 1 | 2 | sim |
| 2 | 4 | não |
| 3 | 8 | não |
| 4 | 19 | sim |
| 5 | nenhuma | - |

A cota é o menor número de casas cujas melhores somam 1 ou mais. Abaixo dela, nenhuma
formação chega.

## Candidatas jogadas para frente

| linha | soldados | distância máxima provada | candidatas | chegam | nós da busca |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 3 | 1 | 3 |
| 2 | 4 | 4 | 16 | 2 | 35 |
| 3 | 8 | 6 | 75 | 3 | 820 |
| 4 | 19 | 8 | 84 | 0 | 209.848 |

A distância máxima é provada em conta exata: se as `n - 1` melhores casas mais uma casa
além dela não chegam a 1, nenhuma candidata usa casa mais longe. Com 20 soldados na linha 4
a lista de candidatas não termina, porque as 19 melhores já somam 1 e qualquer vigésima
casa serve. Por isso a de 20 veio de outro caminho.

## O jogo de trás para frente

| linha | mínimo | formações mínimas | formações por nível |
|---|---|---|---|
| 1 | 2 | 1 | 1, 4 |
| 2 | 4 | 2 | 1, 4, 24, 180 |
| 3 | 8 | 3 | 1, 4, 24, 180, 1.440, 11.666, 96.236, 800.524 |

Na linha 4 ele não chega: são 19 voltas, e o nível 7 já tem 800 mil formações. A busca
que achou a de 20 (`reversa.py`) é o mesmo jogo de trás para frente com duas podas. Uma é o
teto da pagoda: desfazer pulos nunca diminui a soma, e a formação final soma no máximo o
que somam as 20 melhores casas. A outra é o custo por altura: um soldado na altura `h`
precisa de pelo menos `N(h) - 1` voltas, com `N(h)` o mínimo da linha `h`. Com as duas, ela acha a formação de 20 depois de visitar 16.851.374 nós, em uns quatro
minutos.

## O que as medidas me corrigiram

- **Eu achava que a pagoda sozinha provava o 20.** Comecei contando com isso, e a
  primeira conta do programa deu cota 19. Em conta exata, as 19 melhores casas somam
  exatamente 1, nem um fio a menos. A pagoda prova 19, e o resto do caminho até 20 é a
  busca nas 84 candidatas.
- **Procurei a formação de 20 só nas 25 casas mais perto do alvo.** Foram 1.008
  candidatas e 250 s de busca para frente, e nenhuma chegou. A formação existe, mas usa uma
  casa a distância 9, fora de onde eu procurei.
- **As duas primeiras buscas de trás para frente estouraram a memória.** A primeira podava
  os soldados na altura 4 com o custo da altura 3 (7 voltas em vez de 18) e passou de 2,5
  GB. A segunda, com o teto da pagoda mas sem parar na primeira formação, passou de 1 GB
  ainda no caso de 19. As duas foram encerradas sem resposta. A que ficou para na primeira
  formação e usa as duas podas juntas.
- **Um processo encerrado continuou vivo.** Parar a tarefa não matou o Python que ela
  tinha aberto, e ele seguiu segurando 2,6 GB até eu encerrar pelo número do processo.

## Rodar

```bash
pip install -e ".[dev]"
pytest
python -m soldados             # cotas, candidatas e a linha 5
python -m soldados 3           # as formações mínimas da linha 3, desenhadas
python ferramentas/medidor.py
python ferramentas/medidor.py --vinte    # a busca de trás para frente da linha 4
```

## Mapa

| arquivo | o que faz |
|---|---|
| `soldados/nucleo.py` | os pulos e a busca para frente, com a pagoda como poda |
| `soldados/pagoda.py` | `Q(raiz 5)` exato, cotas, candidatas, soma infinita |
| `soldados/juiz.py` | o jogo de trás para frente sem pagoda, linhas 1 a 3 |
| `soldados/reversa.py` | a busca que achou a formação de 20 |
| `soldados/medidas.py` | as tabelas, e a formação de 20 guardada |
| `testes/test_medidas.py` | os números presos, e a formação de 20 conferida pulo a pulo |

36 testes. MIT.
