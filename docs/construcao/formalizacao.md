# Formalização do Star Battle em CNF

*Bancada. Derivada na sessão de 2026-07-06 (par socrático). É a base direta da
Seção 2 do relatório e a especificação que o gerador DIMACS implementa.*

Variante: **1 estrela** por linha, coluna e região (sem "exatamente-k", logo sem
somador). Grade `N×N`; as regiões são uma **partição** da grade em `N` blocos de
formato arbitrário, dados da instância.

## 1. Variáveis

Uma variável booleana por célula:

- **conjunto:** `s_{i,j}`, com `i,j ∈ {1,…,N}`
- **interpretação:** `s_{i,j}` verdadeira ⟺ há estrela na célula `(i,j)`
- **codificação numérica (DIMACS):** `s_{i,j} → N(i−1) + j`, bijeção sobre `1..N²`
  - `N(i−1)` = quantas linhas completas vêm antes da linha `i`, cada uma com `N`
    células; ancora a contagem em 0, então a linha 1 ocupa `1..N`.
  - sanidade: `(1,1) → 1`, `(1,N) → N`, `(N,N) → N²`.

Total: **`N²` variáveis.**

O booleano é o one-hot do Sudoku *colapsado*: como a célula só tem dois estados
(estrela / vazia), a própria variável proposicional os distingue — não precisa do
índice de valor `v` que o Sudoku exigia (`n³` lá vira `N²` aqui).

## 2. Famílias de cláusulas

Regras 1–3 ("exatamente uma por linha/coluna/região") usam o tijolo do Sudoku:
**exatamente-um = ao-menos-um ∧ no-máximo-um**. Regra 4 ("estrelas não se tocam")
usa a exclusão de par adjacente da coloração de grafos.

Seja `R_r ⊆ {1,…,N}²` o conjunto de células da região `r` (`r ∈ {1,…,N}`), dado da
instância.

| # | família | cláusula genérica | quantificação |
|---|---|---|---|
| A | `at-least-one` coluna (**âncora**) | `⋁_{i=1}^{N} s_{i,j}` | cada coluna `j` |
| B | `at-most-one` linha | `¬s_{i,j} ∨ ¬s_{i,j'}` | cada linha `i`, `1 ≤ j < j' ≤ N` |
| C | `at-most-one` coluna | `¬s_{i,j} ∨ ¬s_{i',j}` | cada coluna `j`, `1 ≤ i < i' ≤ N` |
| D | `at-most-one` região | `¬s_{i,j} ∨ ¬s_{i',j'}` | cada `r`, `{(i,j),(i',j')} ⊆ R_r` distintas |
| E | não-adjacência | `¬s_{i,j} ∨ ¬s_{i',j'}` | king-vizinhas (ver predicado) |

**Predicado de adjacência (rei / 8 vizinhos):** `(i,j)` toca `(i',j')` ⟺

```
|i − i'| ≤ 1  ∧  |j − j'| ≤ 1  ∧  (|i − i'| ≠ 0 ∨ |j − j'| ≠ 0)
```

As duas primeiras condições desenham o quadrado 3×3 centrado em `(i,j)`; a terceira
(De Morgan de "não são ambas zero") fura o **centro** — sem ela, o par `(i,j)=(i',j')`
geraria `¬s_{i,j} ∨ ¬s_{i,j} = ¬s_{i,j}`, proibindo *toda* estrela da grade.

> **Por que só a âncora `at-least-one`, e por que a coluna?** Ver §4. A âncora pode
> ser qualquer um dos três eixos; a coluna é escolha arbitrária.

## 3. Contagem

Pares de um escopo de `N` elementos: `C(N,2) = N(N−1)/2` (não `(N−1)!` — coincide em
`N=4` por azar, quebra em `N=5`).

| família | contagem |
|---|---|
| variáveis | `N²` |
| A — `at-least-one` coluna | `N` |
| B — `at-most-one` linha | `N · N(N−1)/2 = N²(N−1)/2` |
| C — `at-most-one` coluna | `N²(N−1)/2` |
| D — `at-most-one` região | `Σ_{r=1}^{N} |R_r|(|R_r|−1)/2` |
| E — não-adjacência | `2(N−1)(2N−1)` |

**Total de cláusulas:**

```
N + N²(N−1) + Σ_{r} |R_r|(|R_r|−1)/2 + 2(N−1)(2N−1)
```

Detalhes da contagem de E (não-adjacência), por tipo de aresta king (cada par
contado uma vez, sentido fixo — evita dupla contagem e bordas):

- horizontais `N(N−1)` + verticais `N(N−1)` + diagonais `↘ (N−1)²` + `↙ (N−1)²`
- `= 2N(N−1) + 2(N−1)² = 2(N−1)(2N−1)`

A contagem **não fecha em `N` puro**: o termo D depende dos tamanhos `|R_r|`, dado da
instância (análogo a `E` = nº de arestas na coloração, que não se calcula de `V`).

## 4. Redundância do `at-least-one` — resultado central (Seção 5 do relatório)

**Hipótese a validar no solver** (oráculo — ver §5): os `at-least-one` de dois dos
três eixos são **redundantes**; basta manter **um** como âncora.

Argumento (mantendo `at-least-one` por coluna como âncora):

1. `at-least-one` + `at-most-one` por coluna ⟹ exatamente `N` estrelas na grade.
2. `N` estrelas em `N` linhas com `at-most-one` por linha (≤1 cada) ⟹ casa-dos-pombos
   força exatamente uma por linha. Logo `at-least-one` por **linha** é consequência.
3. `N` estrelas em `N` regiões (partição) com `at-most-one` por região ⟹ mesma
   casa-dos-pombos ⟹ `at-least-one` por **região** é consequência.

Derruba **2 dos 3** `at-least-one`. **Não** os três: sem nenhuma âncora, a grade
**vazia** (zero estrelas) satisfaz todos os `at-most-one` (≤1) e a não-adjacência —
o solver devolveria um tabuleiro vazio como "solução". Pelo menos um `at-least-one`
tem que fixar a existência das `N` estrelas.

**Contraste com o Sudoku** (a re-derivação, não a repetição da regra):

| | Sudoku | Star Battle |
|---|---|---|
| o que ancora as `N` "coisas" | restrição de **célula** (família à parte) | um dos próprios `at-least-one` de escopo |
| `at-least-one` de escopo que caem | **os 3** (âncora externa) | **2 de 3** (âncora promovida) |

No Sudoku a âncora vinha de graça de uma família separada (cada célula tem
exatamente um valor → preenchimento total), então os três escopos caíam. No Star
Battle não há restrição de célula — a célula pode ficar vazia —, então um
`at-least-one` de escopo é **promovido a âncora** e paga o pedágio de ficar. O
argumento do Sudoku (preenchimento + no-máximo-um) quebra; a conclusão sobrevive por
outra porta (contagem cruzada entre eixos).

## 5. Como o solver valida a redundância (oráculo)

Formalização não se avalia no olho. Quando o gerador existir, para cada instância de
teste emitir **duas** versões — mínima (só a âncora) e ingênua (os 3 `at-least-one`)
— e conferir que têm o **mesmo conjunto de soluções**:

- mesmo veredito SAT/UNSAT em toda instância;
- todo modelo da mínima satisfaz a ingênua.

Um modelo da mínima que viole a ingênua ⟹ o corte está furado.
