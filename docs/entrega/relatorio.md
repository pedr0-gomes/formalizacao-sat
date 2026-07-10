# Formalização do Star Battle em Lógica Proposicional e SAT

**Disciplina:** Lógica para Ciência da Computação  
**Professor:** Luis Henrique Bustamante  
**Aluno:** Pedro Gomes Sampaio  
**Repositório:** https://github.com/pedr0-gomes/formalizacao-sat  
**Data:** julho de 2026

---

## 1. Introdução

**Star Battle** (Batalha Estelar) é um puzzle combinatório publicado regularmente em
revistas de lógica. Uma instância consiste em um tabuleiro `N×N` dividido em `N` regiões
de formato arbitrário. O objetivo é posicionar exatamente **uma estrela por linha, uma por
coluna e uma por região**, com a restrição adicional de que nenhum par de estrelas pode
ocupar células adjacentes — incluindo diagonais (movimento de rei no xadrez).

O puzzle é interessante do ponto de vista computacional por duas razões. Primeiro, combina
dois padrões clássicos de codificação SAT: o **exatamente-um por escopo** (linha, coluna,
região), que aparece no Sudoku, e a **exclusão de par adjacente** por grafo de vizinhança,
que aparece na coloração de grafos. Resolver o Star Battle equivale a encontrar um modelo
que satisfaz simultaneamente essas duas famílias de restrições — tarefa natural para um
SAT solver. Segundo, o problema pertence à classe NP-completa: verificar que uma proposta
de solução é válida é polinomial, mas encontrar uma solução requer, em geral, busca
combinatória exponencial no pior caso.

O trabalho formaliza o Star Battle em Forma Normal Conjuntiva (FNC), implementa um gerador
de instâncias no formato DIMACS e experimenta o solver kissat em cinco instâncias de
tamanhos crescentes.

---

## 2. Formalização

### 2.1 Variáveis proposicionais

Para uma grade `N×N`, define-se uma variável booleana por célula:

> **s_{i,j}** é verdadeira se e somente se há uma estrela na célula `(i, j)`.

com `i, j ∈ {1, …, N}`. A codificação numérica para o formato DIMACS usa a bijeção:

```
s_{i,j}  →  N·(i − 1) + j
```

que mapeia as `N²` variáveis para os inteiros `1, 2, …, N²` sem colisão. Sanidade:
`s_{1,1} → 1`, `s_{1,N} → N`, `s_{N,N} → N²`.

**Total: N² variáveis.**

A variável proposicional distingue diretamente os dois estados da célula (estrela/vazia) e
não precisa de índice de valor adicional — ao contrário do Sudoku, onde cada célula `(i,j)`
tem `N` estados possíveis e exige `N³` variáveis.

### 2.2 Famílias de cláusulas

Seja `R_r ⊆ {1,…,N}²` o conjunto de células da região `r`, com `r ∈ {1,…,N}`. As regiões
formam uma **partição** da grade (dado da instância).

As restrições do puzzle se traduzem em cinco famílias de cláusulas em FNC:

---

**Família A — at-least-one por coluna (âncora)**

```
Para cada coluna j ∈ {1,…,N}:    s_{1,j} ∨ s_{2,j} ∨ … ∨ s_{N,j}
```

Garante que cada coluna tem ao menos uma estrela. É a **âncora de existência**: impede que
o solver retorne a grade vazia como solução (ver §2.3).

---

**Família B — at-most-one por linha**

```
Para cada linha i e par j < j':    ¬s_{i,j} ∨ ¬s_{i,j'}
```

Garante que cada linha tem no máximo uma estrela. Para cada linha, gera `C(N,2) = N(N−1)/2`
cláusulas binárias.

---

**Família C — at-most-one por coluna**

```
Para cada coluna j e par i < i':    ¬s_{i,j} ∨ ¬s_{i',j}
```

Garante que cada coluna tem no máximo uma estrela. Mesma contagem da família B.

---

**Família D — at-most-one por região**

```
Para cada região r e par de células {(i,j), (i',j')} ⊆ R_r:    ¬s_{i,j} ∨ ¬s_{i',j'}
```

Garante que cada região tem no máximo uma estrela. Gera `C(|R_r|, 2)` cláusulas por região.

---

**Família E — não-adjacência (movimento de rei)**

```
Para cada par de células king-adjacentes (i,j), (i',j'):    ¬s_{i,j} ∨ ¬s_{i',j'}
```

Dois células são king-adjacentes se `|i − i'| ≤ 1`, `|j − j'| ≤ 1` e `(i,j) ≠ (i',j')`.
Isso corresponde aos 8 vizinhos de uma célula interior. Cada par é contado uma vez (sentido
fixo: `i' > i`, ou `i' = i` e `j' > j`).

---

### 2.3 Redundância do at-least-one — resultado central

A fórmula completa inclui apenas **um** `at-least-one` (família A). Os `at-least-one` por
linha e por região são **redundantes** e podem ser omitidos sem perda de soluções.

O argumento usa o **princípio da casa dos pombos** em dois passos:

1. A família A garante ao menos uma estrela por coluna → ao menos `N` estrelas na grade.
   A família C garante no máximo uma por coluna → **exatamente** `N` estrelas.

2. Com `N` estrelas distribuídas em `N` linhas com no máximo uma por linha (família B):
   se alguma linha tivesse zero, as `N` estrelas ocupariam apenas `N−1` linhas, mas
   cada linha aceita no máximo uma — contradição. Logo toda linha tem exatamente uma.
   O `at-least-one` por **linha** é consequência de A + B + C.

3. O mesmo argumento se repete para as regiões: `N` estrelas, `N` regiões, no máximo
   uma por região (família D) → exatamente uma por região. O `at-least-one` por **região**
   é consequência de A + C + D.

Caem **2 dos 3** `at-least-one`. Não os três: sem nenhuma âncora, a grade vazia satisfaz
todas as restrições `at-most-one` e não-adjacência trivialmente — o solver retornaria zero
estrelas como "solução". Pelo menos um `at-least-one` é necessário para fixar a existência
das `N` estrelas.

**Contraste com o Sudoku.** No Sudoku existe uma família separada de restrição de célula
(cada célula deve ter exatamente um valor), que age como âncora externa e faz cair os três
`at-least-one` de escopo. No Star Battle não há restrição de célula — uma célula pode ficar
vazia —, então um `at-least-one` de escopo é *promovido a âncora* e permanece. O argumento
do Sudoku (preenchimento total + no-máximo-um) não se aplica diretamente; a conclusão
sobrevive por contagem cruzada entre eixos.

### 2.4 Contagem de cláusulas

| Família | Cláusula | Quantidade |
|---------|----------|------------|
| A — at-least-one coluna | comprimento N | N |
| B — at-most-one linha | binárias | N²(N−1)/2 |
| C — at-most-one coluna | binárias | N²(N−1)/2 |
| D — at-most-one região | binárias | Σ_r C(\|R_r\|, 2) |
| E — não-adjacência | binárias | 2(N−1)(2N−1) |

**Total de cláusulas:**

```
N  +  N²(N−1)  +  Σ_r |R_r|(|R_r|−1)/2  +  2(N−1)(2N−1)
```

A contagem de E por tipo de aresta king (sem dupla contagem):
horizontais `N(N−1)` + verticais `N(N−1)` + diagonais-↘ `(N−1)²` + diagonais-↙ `(N−1)²`
= `2(N−1)(2N−1)`.

O termo D depende dos tamanhos `|R_r|`, que são dados da instância — não se expressam em
`N` puro, de forma análoga ao número de arestas na coloração de grafos, que depende da
topologia do grafo e não apenas do número de vértices.

**Verificação empírica (N=4, regiões 2×2):**

```
N=4, |R_r|=4 para todos os r:
A: 4
B: 4·6 = 24
C: 24
D: 4·C(4,2) = 4·6 = 24
E: 2·3·7 = 42
Total esperado: 4+24+24+24+42 = 118   ✓  (cabeçalho DIMACS: p cnf 16 118)
```

---

## 3. Implementação

O gerador está em `src/gerador.py` e foi escrito em Python. Recebe o caminho de um arquivo
`.txt` descrevendo a grade e emite o DIMACS CNF na saída padrão:

```
python3 src/gerador.py grid.txt | kissat
```

### 3.1 Formato de entrada

O arquivo de entrada é uma grade `N×N` de inteiros separados por espaço, onde cada valor
identifica a região da célula (1 a N):

```
1 1 2 2
1 1 2 2
3 3 4 4
3 3 4 4
```

O tamanho N é inferido pelo número de linhas. A função `parse_grid` lê o arquivo e retorna
um dicionário `{id_região → [(i, j), …]}`.

### 3.2 Função de codificação

```python
def var(i, j, N):
    return N * (i - 1) + j
```

Bijeção direta da fórmula da Seção 2.1. Usada em toda geração de cláusulas.

### 3.3 Geração das famílias

Cada família é uma função separada que retorna uma lista de cláusulas (cada cláusula é uma
lista de inteiros com sinal):

```python
def clauses_A(N):          # at-least-one por coluna
    return [[var(i,j,N) for i in range(1,N+1)] for j in range(1,N+1)]

def clauses_B(N):          # at-most-one por linha
    clauses = []
    for i in range(1, N+1):
        for j in range(1, N):
            for jp in range(j+1, N+1):
                clauses.append([-var(i,j,N), -var(i,jp,N)])
    return clauses

def clauses_D(regions, N): # at-most-one por região
    clauses = []
    for cells in regions.values():
        for v in range(len(cells)-1):
            i,j = cells[v]
            for vp in range(v+1, len(cells)):
                i2,j2 = cells[vp]
                clauses.append([-var(i,j,N), -var(i2,j2,N)])
    return clauses
```

As famílias C e E seguem o mesmo padrão. A função `emit_dimacs` escreve o cabeçalho
`p cnf N² M` e cada cláusula terminada em `0`, conforme o formato DIMACS.

### 3.4 Verificação de sanidade

O número de cláusulas `M` declarado no cabeçalho é calculado automaticamente pelo
`len(clauses)` em `emit_dimacs`, de forma que cabeçalho e conteúdo são sempre consistentes.
O kissat rejeita arquivos com contagens divergentes.

---

## 4. Experimentação

Todas as instâncias foram geradas por `src/gerador.py` e executadas com:

```
python3 src/gerador.py <grid.txt> | kissat
```

As saídas completas estão em `docs/entrega/saidas/`.

### 4.1 Tabela de resultados

| # | Grade | N | Variáveis | Cláusulas | Resultado | Conflitos | Propagações | Tempo |
|---|-------|---|-----------|-----------|-----------|-----------|-------------|-------|
| 1 | grid_01_4x4_sat   | 4 | 16 | 118 | **SAT**   | 0  | 194 | < 0,01 s |
| 2 | grid_02_4x4_unsat | 4 | 16 | 130 | **UNSAT** | 0  | 202 | < 0,01 s |
| 3 | grid_03_5x5_sat   | 5 | 25 | 227 | **SAT**   | 0  | 45  | < 0,01 s |
| 4 | grid_04_5x5_unsat | 5 | 25 | 261 | **UNSAT** | 0  | 403 | < 0,01 s |
| 5 | grid_05_6x6_sat   | 6 | 36 | 393 | **SAT**   | 13 | 810 | 0,01 s   |

### 4.2 Descrição das instâncias

**Instância 1 — 4×4 SAT (baseline)**  
Quatro regiões 2×2 (quadrantes). Layout simétrico, solução esperada analiticamente.

```
1 1 2 2
1 1 2 2
3 3 4 4
3 3 4 4
```

**Instância 2 — 4×4 UNSAT (conflito de coluna)**  
Regiões 1 e 2 têm células exclusivamente na coluna 1 (R1 = {(1,1),(3,1)},
R2 = {(2,1),(4,1)}). Cada região exige uma estrela na coluna 1; a família C proíbe duas
estrelas na mesma coluna. Conflito estrutural imediato.

```
1 3 3 4
2 3 3 4
1 3 3 4
2 3 3 4
```

**Instância 3 — 5×5 SAT**  
Cinco regiões conectadas de formato irregular.

```
1 1 2 2 2
1 1 2 3 3
4 1 2 3 3
4 4 5 5 3
4 4 5 5 5
```

**Instância 4 — 5×5 UNSAT (conflito de linha)**  
Regiões 1 e 2 têm células exclusivamente na linha 1 (R1 = {(1,1),(1,2)},
R2 = {(1,3),(1,4)}). Conflito análogo ao da instância 2, no eixo da linha.

```
1 1 2 2 3
4 4 4 4 3
4 5 5 4 3
4 5 5 4 3
4 4 4 4 3
```

**Instância 5 — 6×6 SAT**  
Seis regiões de tamanhos variados (4 a 8 células).

```
1 1 2 2 3 3
1 2 2 2 3 3
1 4 4 4 4 3
5 4 4 4 6 6
5 5 4 6 6 6
5 5 5 6 6 6
```

### 4.3 Soluções reconstruídas (instâncias SAT)

O modelo retornado pelo kissat é uma linha `v` com os literais de todas as variáveis.
A solução é reconstruída identificando as variáveis positivas e aplicando a bijeção inversa
`s_{i,j} = var^{-1}(k)`: `i = ⌈k/N⌉`, `j = k − N·(i−1)`.

**Instância 1 (4×4)** — vars positivas: `3, 5, 12, 14`

| Variável | (i, j) | Região |
|----------|--------|--------|
| 3  | (1, 3) | R2 |
| 5  | (2, 1) | R1 |
| 12 | (3, 4) | R4 |
| 14 | (4, 2) | R3 |

Verificação: linhas {1,2,3,4} ✓ · colunas {3,1,4,2} ✓ · regiões {R2,R1,R4,R3} ✓ ·
adjacência: |Δcol| ∈ {2,3,2} ✓

```
. . ★ .
★ . . .
. . . ★
. ★ . .
```

**Instância 3 (5×5)** — vars positivas: `1, 8, 15, 17, 24`

| Variável | (i, j) | Região |
|----------|--------|--------|
| 1  | (1, 1) | R1 |
| 8  | (2, 3) | R2 |
| 15 | (3, 5) | R3 |
| 17 | (4, 2) | R4 |
| 24 | (5, 4) | R5 |

Verificação: linhas {1,2,3,4,5} ✓ · colunas {1,3,5,2,4} ✓ · regiões {R1–R5} ✓ ·
adjacência: |Δcol| ∈ {2,2,3,2} ✓

```
★ . . . .
. . ★ . .
. . . . ★
. ★ . . .
. . . ★ .
```

**Instância 5 (6×6)** — vars positivas: `4, 7, 18, 21, 29, 32`

| Variável | (i, j) | Região |
|----------|--------|--------|
| 4  | (1, 4) | R2 |
| 7  | (2, 1) | R1 |
| 18 | (3, 6) | R3 |
| 21 | (4, 3) | R4 |
| 29 | (5, 5) | R6 |
| 32 | (6, 2) | R5 |

Verificação: linhas {1–6} ✓ · colunas {4,1,6,3,5,2} ✓ · regiões {R2,R1,R3,R4,R6,R5} ✓ ·
adjacência: |Δcol| ∈ {3,5,3,2,3} ✓

```
. . . ★ . .
★ . . . . .
. . . . . ★
. . ★ . . .
. . . . ★ .
. ★ . . . .
```

*Observação:* o solver encontrou uma solução diferente da que foi projetada no layout do
grid, confirmando que a instância 5 tem múltiplas soluções — comportamento esperado para
um puzzle sem configuração determinística única.

---

## 5. Análise e Conclusão

### 5.1 Escalonamento

Variáveis crescem como `N²` (16 → 25 → 36) e cláusulas crescem mais rápido — de 118
(N=4) a 393 (N=6). O crescimento é dominado pelas famílias de pares `at-most-one`
(B + C + D), que somam `O(N⁴)` no pior caso. A família E adiciona `O(N²)` cláusulas e
contribui pouco para o total.

As instâncias UNSAT têm mais cláusulas que as SAT de mesmo N (130 > 118 e 261 > 227)
porque os layouts de conflito geram regiões menores e mais fragmentadas, aumentando a
contagem da família D.

### 5.2 Zero conflitos nas instâncias 1–4: BCP suficiente

Nas quatro primeiras instâncias, o kissat decidiu sem busca — a **propagação unitária**
(BCP, *boolean constraint propagation*) foi suficiente para inferir todos os valores.

Para as instâncias **UNSAT** (2 e 4), isso é esperado: o conflito é estrutural e raso.
Assim que o solver começa a propagar as cláusulas das famílias A e C, uma unidade força
a estrela de R1 na coluna 1 (ou linha 1), o que propaga uma negação que entra em conflito
direto com a estrela obrigatória de R2 no mesmo escopo. Nenhuma escolha de *branching*
é necessária.

Para as instâncias **SAT** (1 e 3), 0 conflitos significa que BCP propagou até uma
solução completa sem nenhum *backtrack* — a estrutura da fórmula força o modelo de forma
determinística a partir das cláusulas unitárias iniciais. Fórmulas com essa propriedade
são chamadas *horn-satisfiable* ou, mais precisamente, dizem-se resolvíveis por *unit
propagation alone*; sua satisfatibilidade é decidível em tempo linear.

### 5.3 Treze conflitos na instância 5: primeiro DPLL real

O grid 6×6 é o único caso onde o solver precisou de busca efetiva — 13 backtrackings
antes de encontrar a solução. Isso indica que a fórmula tem **ambiguidade suficiente**
para que BCP não resolva: após propagar as implicações diretas, resta escolha genuína
entre atribuições igualmente consistentes. O solver faz uma escolha, detecta contradição,
reverte e tenta outra — o loop central do algoritmo DPLL.

O número baixo (13) ainda classifica a instância como trivial em escala absoluta, mas é
um **salto qualitativo**: pela primeira vez o mecanismo de busca do DPLL foi acionado.
Instâncias maiores (N=8, N=10) provavelmente exibiriam crescimento exponencial nos
conflitos, refletindo a dificuldade NP-completa do problema.

### 5.4 Simetria versus irregularidade

O grid 5×5 SAT (0 conflitos, 45 propagações) foi *mais fácil* que o 4×4 SAT (0 conflitos,
194 propagações), apesar de ser maior. A causa provável é a distribuição das regiões: as
regiões irregulares do 5×5 geram mais cláusulas D que propagam fortemente (cada par de
células intra-região é uma cláusula), enquanto as quatro regiões 2×2 do 4×4 geram menos
propagação forçada por unidade estrutural e exigem mais trabalho de BCP antes de fixar
o modelo completo.

### 5.5 Eficiência da formalização

A formalização com a redução do `at-least-one` elimina `2N` cláusulas de comprimento N
(ao-menos-um por linha e por região) sem alterar o conjunto de soluções. A economia é
modesta em termos de contagem absoluta, mas demonstra um princípio importante: cláusulas
redundantes não afetam a correção do solver, mas afetam a eficiência — cláusulas
desnecessárias aumentam o espaço de propagação sem adicionar informação.

Uma formalização alternativa usaria **codificação binária** das variáveis: em vez de `N²`
booleanos (um por célula), codificar a posição da estrela em cada linha como `log₂N` bits.
Isso reduziria o número de variáveis de `N²` para `N·log₂N`, mas exigiria cláusulas de
decodificação adicionais (transformação de Tseitin). Em problemas desta escala o tradeoff
não favorece a codificação binária; a one-hot é mais natural para os solvers DPLL/CDCL
modernos, que exploram a estrutura de cláusulas curtas para propagar com eficiência.

### 5.6 Conclusão

A formalização do Star Battle em FNC é direta e compacta. As cinco famílias de cláusulas
mapeiam um-a-um as regras do puzzle: três cobrem a bijeção linha-coluna-região, uma
impõe a não-adjacência e uma ancora a existência das estrelas. A redução do `at-least-one`
por casas-dos-pombos confirma que a fórmula mínima é estritamente menor que a ingênua,
com mesma semântica.

Os experimentos mostram que instâncias pequenas (N ≤ 5) são decididas por propagação pura,
enquanto N=6 já exige busca com backtracking. O comportamento do kissat ilustra
concretamente a diferença entre inferência (BCP) e busca (DPLL): as instâncias UNSAT
foram refutadas sem explorar nenhuma alternativa, e as SAT menores foram resolvidas sem
nenhum backtrack — apenas o 6×6 cruzou para o regime de busca.

---

## Referências

[1] Avigad, J. *Mathematical Logic and Computation*. Cambridge University Press, 2022.

[2] Biere, A.; Heule, M.; van Maaren, H.; Walsh, T. *Handbook of Satisfiability*. IOS Press,
2021. 2ª ed.

[3] Biere, A. *Kissat SAT Solver*. Disponível em: https://github.com/arminbiere/kissat

---

## Anexos

### A. Conteúdo do repositório

```
src/gerador.py                  — gerador de instâncias DIMACS
docs/construcao/
  formalizacao.md               — derivação das famílias de cláusulas
  experimentos.md               — notas dos experimentos
  grid_01_4x4_sat.txt           — layout das instâncias
  grid_02_4x4_unsat.txt
  grid_03_5x5_sat.txt
  grid_04_5x5_unsat.txt
  grid_05_6x6_sat.txt
docs/entrega/
  instancias/                   — arquivos .cnf gerados
  saidas/                       — saída completa do kissat
```

