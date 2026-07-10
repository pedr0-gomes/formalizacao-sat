# Formalização SAT — Star Battle

Trabalho de **Lógica para Ciência da Computação** (UFCA, 2026.1).
Formalização do puzzle Star Battle em CNF e verificação experimental com SAT solver.

## Dependências

- Python 3
- [kissat](https://github.com/arminbiere/kissat): `sudo apt install kissat`

## Uso

O gerador lê um grid de regiões no formato `.txt` e emite DIMACS CNF na saída padrão.

```sh
python3 src/gerador.py <grid.txt> | kissat
```

Exemplo com uma das instâncias incluídas:

```sh
python3 src/gerador.py docs/construcao/grid_01_4x4_sat.txt | kissat
```

Para salvar o CNF em arquivo:

```sh
python3 src/gerador.py docs/construcao/grid_01_4x4_sat.txt > instancia.cnf
kissat instancia.cnf
```

## Formato do grid

Arquivo `.txt` com N linhas e N inteiros por linha, separados por espaço.
Cada inteiro é o ID da região (1 a N) da célula correspondente.

Exemplo — grid 4×4 com 4 regiões (cada região ocupa um quadrante):

```
1 1 2 2
1 1 2 2
3 3 4 4
3 3 4 4
```

## Instâncias incluídas

| Arquivo | Tamanho | Resultado |
|---|---|---|
| `docs/construcao/grid_01_4x4_sat.txt` | 4×4 | SAT |
| `docs/construcao/grid_02_4x4_unsat.txt` | 4×4 | UNSAT |
| `docs/construcao/grid_03_5x5_sat.txt` | 5×5 | SAT |
| `docs/construcao/grid_04_5x5_unsat.txt` | 5×5 | UNSAT |
| `docs/construcao/grid_05_6x6_sat.txt` | 6×6 | SAT |

CNFs pré-gerados e saídas do solver estão em `docs/entrega/instancias/` e `docs/entrega/saidas/`.

## Estrutura

```
src/gerador.py          gerador de instâncias DIMACS
docs/construcao/        grids de entrada + formalização + experimentos
docs/entrega/           relatório + CNFs + saídas do solver
```

## Relatório

`docs/entrega/relatorio.pdf`
