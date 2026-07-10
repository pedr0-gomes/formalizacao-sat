# Experimentos SAT/UNSAT — Star Battle

## Instâncias

| # | Arquivo | N | Resultado | Vars | Cláusulas | Conflitos | Propagações |
|---|---------|---|-----------|------|-----------|-----------|-------------|
| 1 | grid_01_4x4_sat   | 4 | **SAT**   | 16  | 118       | 0         | 194         |
| 2 | grid_02_4x4_unsat | 4 | **UNSAT** | 16  | 130       | 0         | 202         |
| 3 | grid_03_5x5_sat   | 5 | **SAT**   | 25  | 227       | 0         | 45          |
| 4 | grid_04_5x5_unsat | 5 | **UNSAT** | 25  | 261       | 0         | 403         |
| 5 | grid_05_6x6_sat   | 6 | **SAT**   | 36  | 393       | 13        | 810         |

CNFs em `docs/entrega/instancias/`. Saídas completas do kissat em `docs/entrega/saidas/`.

---

## Descrição das instâncias

### Grid 01 — 4×4 SAT (baseline)
Quatro regiões 2×2 simétricas (quadrantes). Solução encontrada: estrelas em
(1,3) (2,1) (3,4) (4,2) — permutação de colunas (3,1,4,2), todos os |Δcol| ≥ 2.

### Grid 02 — 4×4 UNSAT (conflito de coluna)
Regiões 1 e 2 têm células exclusivamente na coluna 1 (R1 = {(1,1),(3,1)},
R2 = {(2,1),(4,1)}). Cada região exige uma estrela; a família C (`at-most-one`
por coluna) proíbe duas estrelas na coluna 1. Conflito estrutural imediato.

### Grid 03 — 5×5 SAT
Cinco regiões conectadas irregulares. Solução encontrada: (1,1) (2,3) (3,5)
(4,2) (5,4) — permutação (1,3,5,2,4), todos os |Δcol| = 2.

### Grid 04 — 5×5 UNSAT (conflito de linha)
Regiões 1 e 2 têm células exclusivamente na linha 1 (R1 = {(1,1),(1,2)},
R2 = {(1,3),(1,4)}). Cada região exige uma estrela; a família B (`at-most-one`
por linha) proíbe duas estrelas na linha 1. Conflito estrutural imediato.

### Grid 05 — 6×6 SAT
Seis regiões de tamanhos variados (4 a 8 células). Solução encontrada:
(1,4) (2,1) (3,6) (4,3) (5,5) (6,2) — permutação (4,1,6,3,5,2), todos os
|Δcol| ≥ 2. O puzzle tem múltiplas soluções (o solver encontrou uma diferente
da que foi projetada no grid).

---

## Análise

### Escalonamento das instâncias

As variáveis crescem como N² (16 → 25 → 36) e as cláusulas crescem mais rápido
— de 118 (N=4) para 393 (N=6), aproximadamente O(N⁴), dominadas pelas famílias
de pares `at-most-one` (B, C, D) e pela família de adjacência (E).

As instâncias UNSAT têm mais cláusulas que as SAT de mesmo N porque os layouts
de conflito geram regiões menores e mais pulverizadas, aumentando a contagem da
família D (`at-most-one` por região).

### 0 conflitos nas instâncias 1–4: BCP suficiente

Nas quatro primeiras instâncias o kissat não precisou de busca — a propagação
unitária (BCP, *boolean constraint propagation*) foi suficiente para decidir.

Para as instâncias **UNSAT** (02 e 04) isso é esperado: o conflito é estrutural
e superficial. Assim que o solver começa a propagar, as cláusulas unitárias
forçam valores que levam imediatamente a uma contradição, sem nenhuma escolha
de branching.

Para as instâncias **SAT** (01 e 03) o resultado é mais interessante: a fórmula
é "fácil" o suficiente que BCP sozinho estreita o espaço de busca até uma
solução única sem precisar de tentativa e erro. A estrutura simétrica do grid
4×4 e a pequena irregularidade do 5×5 não criam ambiguidade suficiente para
forçar backtracking.

### 13 conflitos na instância 5: primeiro DPLL real

O grid 6×6 é o único caso onde o solver precisou de busca efetiva — 13
conflitos de backtracking antes de encontrar uma solução. Isso significa que a
fórmula tem ambiguidade suficiente para que BCP não resolva: o solver faz uma
escolha, chega a uma contradição, volta atrás (*backtrack*) e tenta outra
atribuição.

O número baixo (13) ainda indica uma instância fácil em escala absoluta, mas é
um salto qualitativo em relação às instâncias menores: pela primeira vez o
procedimento DPLL entrou de verdade no laço de busca.

### Simetria vs. irregularidade

O grid 5×5 SAT (0 conflitos, 45 propagações) foi *mais fácil* para o solver
que o 4×4 SAT (0 conflitos, 194 propagações), mesmo sendo maior. A causa
provável é a estrutura das regiões: as regiões irregulares do 5×5 criam mais
cláusulas da família D que propagam fortemente, enquanto as regiões 2×2
simétricas do 4×4 geram menos propagação forçada e exigem mais trabalho de BCP
para fechar o modelo.
