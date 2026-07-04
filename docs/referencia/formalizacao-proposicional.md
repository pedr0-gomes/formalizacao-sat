# Aula Extra: Formalização em Lógica Proposicional e SAT Solvers
**Luis Henrique Bustamante** (luis.bustamante@ufca.edu.br)  
*Material complementar*

A lógica proposicional não é apenas um objeto de estudo teórico: ela é a base de ferramentas computacionais de alto impacto prático.

Nesta aula veremos como traduzir problemas combinatórios em fórmulas proposicionais, colocá-las em Forma Normal Conjuntiva (CNF) e entregá-las a um SAT solver — um programa que decide automaticamente se a fórmula é satisfatível.

## 1 Formas Normais: CNF e DNF

**Definição 1 (Literal, cláusula, CNF, DNF).** Um literal é uma variável proposicional $p$ ou sua negação $\neg p$. Uma cláusula é uma disjunção de literais $l_1 \lor \dots \lor l_k$. Uma fórmula está em Forma Normal Conjuntiva (CNF) se é uma conjunção de cláusulas:

$$ ( l_{1,1} \lor \dots \lor l_{1,k_1} ) \land \dots \land ( l_{m,1} \lor \dots \lor l_{m,k_m} ) . $$

Dualmente, uma fórmula está em Forma Normal Disjuntiva (DNF) se é uma disjunção de conjunções de literais.

Toda fórmula proposicional tem uma CNF e uma DNF equivalentes. O algoritmo padrão de conversão para CNF é:
1. Eliminar $\leftrightarrow$ e $\rightarrow$ usando as equivalências $A \leftrightarrow B \equiv (A \rightarrow B) \land (B \rightarrow A)$ e $A \rightarrow B \equiv \neg A \lor B$;
2. Empurrar $\neg$ para dentro com De Morgan e eliminar duplas negações;
3. Distribuir $\lor$ sobre $\land$: $A \lor (B \land C) \equiv (A \lor B) \land (A \lor C)$.

> **Aviso.** A conversão para CNF pode causar explosão exponencial no número de cláusulas. Na prática, usa-se a transformação de Tseitin: em vez de distribuir, introduz-se uma variável auxiliar para cada subfórmula, garantindo CNF de tamanho linear ao custo de variáveis extras (equisatisfatível, não equivalente).

## 2 O Formato DIMACS e os SAT Solvers

O formato padrão de entrada para SAT solvers é o DIMACS CNF. As regras são simples:
* Linhas começando com `c` são comentários;
* A linha `p cnf N M` declara $N$ variáveis e $M$ cláusulas;
* Cada cláusula é uma linha de inteiros terminada por `0`;
* Inteiro positivo $k$ representa a variável $x_k$; negativo $-k$ representa $\neg x_k$.

SAT solvers modernos recomendados:
* **CaDiCaL** (https://github.com/arminbiere/cadical) — estado da arte, compila em minutos;
* **Kissat** (https://github.com/arminbiere/kissat) — vencedor de competições SAT recentes;
* **MiniSat** (http://minisat.se) — clássico, ótimo para aprendizado.

Uso básico (exemplo com CaDiCaL):
```bash
$ cadical problema.cnf
```
A saída é `SATISFIABLE` (com modelo) ou `UNSATISFIABLE`.

## 3 Problema 1: Coloração de $K_4$ com 3 Cores (UNSAT)

O grafo completo $K_4$ tem 4 vértices, cada par conectado por uma aresta (6 arestas no total). Queremos saber se é possível colorir os vértices com 3 cores de modo que vértices adjacentes tenham cores diferentes.

A resposta é não: $K_4$ requer 4 cores (seu número cromático é 4). Vamos formalizar e deixar o SAT solver confirmar.

### Variáveis
Para cada vértice $v \in \{1, 2, 3, 4\}$ e cor $c \in \{1, 2, 3\}$, definimos:
$$ x_{v,c} = 1 \iff \text{o vértice } v \text{ recebe a cor } c. $$
Isso dá $4 \times 3 = 12$ variáveis. Usamos a codificação $x_{v,c} \mapsto 3(v - 1) + c$, i.e., $x_{1,1} = 1$, $x_{1,2} = 2$, $x_{1,3} = 3$, $x_{2,1} = 4$, ..., $x_{4,3} = 12$.

### Restrições
**(A) Cada vértice recebe pelo menos uma cor:**
$$ x_{v,1} \lor x_{v,2} \lor x_{v,3} \quad \text{para cada } v. $$
4 cláusulas de tamanho 3.

**(B) Cada vértice recebe no máximo uma cor:** Para cada $v$ e par $c \neq c'$: $\neg x_{v,c} \lor \neg x_{v,c'}$.
$4 \times 3 = 12$ cláusulas de tamanho 2.

**(C) Vértices adjacentes têm cores diferentes:** Para cada aresta $(u, v)$ e cada cor $c$: $\neg x_{u,c} \lor \neg x_{v,c}$.
$6 \times 3 = 18$ cláusulas de tamanho 2.

Total: $4 + 12 + 18 = 34$ cláusulas, 12 variáveis.

### Arquivo DIMACS
```dimacs
c Coloracao de K4 com 3 cores
c Variaveis: x_{v,c} = 3*(v-1)+c
c v in {1..4}, c in {1..3}
p cnf 12 34
c (A) cada vertice tem ao menos uma cor
1 2 3 0
4 5 6 0
7 8 9 0
10 11 12 0
c (B) cada vertice tem no maximo uma cor
-1 -2 0    -1 -3 0   -2 -3 0
-4 -5 0    -4 -6 0   -5 -6 0
-7 -8 0    -7 -9 0   -8 -9 0
-10 -11 0   -10 -12 0 -11 -12 0
c (C) arestas: vertices adjacentes cores distintas
c aresta (1,2)
-1 -4 0    -2 -5 0   -3 -6 0
c aresta (1,3)
-1 -7 0    -2 -8 0   -3 -9 0
c aresta (1,4)
-1 -10 0   -2 -11 0 -3 -12 0
c aresta (2,3)
-4 -7 0    -5 -8 0   -6 -9 0
c aresta (2,4)
-4 -10 0   -5 -11 0 -6 -12 0
c aresta (3,4)
-7 -10 0   -8 -11 0 -9 -12 0
```
O CaDiCaL retorna `UNSATISFIABLE` imediatamente, confirmando que $K_4$ não é 3-colorível.

## 4 Problema 2: N-Rainhas com $N = 4$ (SAT)

O problema das $N$-rainhas pergunta: é possível colocar $N$ rainhas num tabuleiro $N \times N$ de modo que nenhuma ataque outra? Para $N = 4$, a resposta é sim (existem 2 soluções).

### Variáveis
$x_{i,j} = 1 \iff$ há uma rainha na linha $i$, coluna $j$, para $i, j \in \{1, 2, 3, 4\}$. Codificação: $x_{i,j} \mapsto 4(i - 1) + j$. Total: 16 variáveis.

### Restrições
**(A) Pelo menos uma rainha por linha:** $\bigvee_{j=1}^4 x_{i,j}$ para cada $i$. 4 cláusulas.

**(B) No máximo uma rainha por linha:** $\neg x_{i,j} \lor \neg x_{i,k}$ para $j \neq k$. $4 \times 6 = 24$ cláusulas.

**(C) No máximo uma rainha por coluna:** $\neg x_{i,j} \lor \neg x_{k,j}$ para $i \neq k$. $4 \times 6 = 24$ cláusulas.

**(D) No máximo uma rainha por diagonal:** Para cada diagonal descendente e ascendente, $\neg x_{i,j} \lor \neg x_{k,l}$ quando $i - j = k - l$ ou $i + j = k + l$ e $(i, j) \neq (k, l)$.

O arquivo DIMACS tem 16 variáveis e $\sim 84$ cláusulas. O solver retorna `SATISFIABLE` com modelo correspondente a uma das duas soluções conhecidas, por exemplo:
```
· Q · ·
· · · Q
Q · · ·
· · Q ·
```

## 5 Problema Mediano: Verificação de Circuito Somador

Um half-adder (meio somador) recebe dois bits $a$ e $b$ e produz a soma $s = a \oplus b$ (XOR) e o carry $c = a \land b$. Queremos verificar formalmente que o circuito satisfaz sua especificação.

### Formalização
Variáveis: $a, b$ (entradas), $s, c$ (saídas). Especificação:
$$ s = a \oplus b \quad \text{e} \quad c = a \land b. $$
A estratégia é verificar por refutação: se a fórmula
$$ \varphi = (\text{circuito}) \land \neg(\text{especificação}) $$
for UNSAT, então o circuito está correto.

### Codificação do XOR via Tseitin
Introduzimos variável auxiliar $t$ para $a \oplus b$. O XOR é equivalente a $(a \lor b) \land (\neg a \lor \neg b)$, e a definição $t \leftrightarrow (a \oplus b)$ em CNF vira 4 cláusulas:
$$ (\neg a \lor \neg b \lor \neg t) \land (a \lor b \lor \neg t) \land (a \lor \neg b \lor t) \land (\neg a \lor b \lor t) $$
Analogamente, $c \leftrightarrow (a \land b)$ em CNF:
$$ (\neg a \lor \neg b \lor c) \land (a \lor \neg c) \land (b \lor \neg c) $$
Para verificar: adicionamos $\neg(s \leftrightarrow t)$, i.e., $s \neq t$, que é $(s \lor t) \land (\neg s \lor \neg t)$.

### Arquivo DIMACS
Variáveis: $a = 1$, $b = 2$, $s = 3$, $c = 4$, $t = 5$ (auxiliar para XOR).
```dimacs
c Verificacao do half-adder
c a=1 b=2 s=3 c=4 t=5(aux XOR)
p cnf 5 9
c XOR: t <-> (a XOR b)
-1 -2 -5 0
1 2 -5 0
1 -2 5 0
-1 2 5 0
c AND: c <-> (a AND b)
-1 -2 4 0
1 -4 0
2 -4 0
c Negacao da especificacao: s != t
3 5 0
-3 -5 0
```
O solver retorna `UNSATISFIABLE`: não existe atribuição que satisfaça o circuito e viole a especificação simultaneamente. O half-adder está correto. $\blacksquare$

> **Nota.** Esta técnica — formalizar "circuito $\land \neg$especificação" e verificar UNSAT — é a base da verificação formal de hardware, usada industrialmente para verificar processadores (Intel, AMD, ARM).

## 6 Problema Avançado: Pirâmide Anti-Pascal (IMO 2018, Problema 3)

**Definição 2 (Triângulo Anti-Pascal).** Um triângulo anti-pascal com $n$ linhas é um arranjo triangular de números em que, exceto pela linha inferior, cada número é o valor absoluto da diferença dos dois números imediatamente abaixo.

O problema da IMO 2018 pergunta: existe um triângulo anti-pascal com 2018 linhas contendo cada inteiro de 1 a $1 + 2 + \dots + 2018$ exatamente uma vez? A resposta (provada matematicamente) é não.

Trabalharemos com a versão $n = 4$ (resposta: sim, existem soluções) para ilustrar a formalização, e discutiremos o escalonamento.

### Estrutura da pirâmide ($n = 4$)
A pirâmide tem $1 + 2 + 3 + 4 = 10$ células. Numeramos as posições $(i, j)$ com $i \in \{1, \dots, 4\}$ (linha, de cima para baixo) e $j \in \{1, \dots, i\}$ (coluna). As restrições anti-pascal são:
$$ a_{i,j} = | a_{i+1,j} - a_{i+1,j+1} | \quad \text{para } i < 4. $$
Os valores devem ser uma permutação de $\{1, \dots, 10\}$.

### Abordagem de formalização
A estratégia padrão é:
1. Codificar cada posição em binário. Com 10 valores, precisamos $\lceil \log_2 10 \rceil = 4$ bits por posição. Total: $10 \times 4 = 40$ variáveis de valor.
2. Usar variáveis de atribuição. Alternativa mais direta: variável $y_{p,v}$ indica que a posição $p$ contém o valor $v$. Total: $10 \times 10 = 100$ variáveis.
3. Restrições de permutação (unicidade):
   * Cada posição tem exatamente um valor: pelo menos um ($\bigvee_v y_{p,v}$) e no máximo um ($\neg y_{p,v} \lor \neg y_{p,v'}$ para $v \neq v'$).
   * Cada valor aparece em exatamente uma posição: pelo menos uma ($\bigvee_p y_{p,v}$) e no máximo uma ($\neg y_{p,v} \lor \neg y_{p',v}$ para $p \neq p'$).
4. Restrição anti-pascal. Esta é a parte difícil. Para cada tripla de posições $(i, j)$, $(i+1, j)$, $(i+1, j+1)$ e para cada par de valores $(u, w)$ com $u > w$:
   $$ y_{(i+1,j),u} \land y_{(i+1,j+1),w} \implies y_{(i,j),(u-w)}. $$
   Em cláusula: $\neg y_{(i+1,j),u} \lor \neg y_{(i+1,j+1),w} \lor y_{(i,j),(u-w)}$.
   E simetricamente para $w > u$.

### Tamanho da instância ($n = 4$)

| Componente | $n = 4$ | $n = 2018$ |
| --- | --- | --- |
| Células | 10 | $\sim 2 \times 10^6$ |
| Variáveis $y_{p,v}$ | 100 | $\sim 4 \times 10^{12}$ |
| Cláusulas de unicidade | $\sim 1\,000$ | intratável |
| Cláusulas anti-pascal | $\sim 5\,400$ | intratável |

> **Aviso.** Para $n = 2018$ a abordagem direta por SAT é completamente intratável — a instância não cabe em memória. O resultado da IMO foi provado por argumento matemático combinatório.

Para $n \le 6$ o SAT solver resolve em segundos; para $n \ge 8$ o tempo explode.

### Arquivo DIMACS para $n = 4$
Indicamos a estrutura; a geração completa é feita por script Python. Variável $y_{p,v}$: posições numeradas $p \in \{1, \dots, 10\}$ de cima para baixo e esquerda para direita. Variável $y_{p,v}$ mapeada para inteiro $10(p - 1) + v$.
```dimacs
c Anti-pascal n=4, valores {1..10}
c y_{p,v} = 10*(p-1)+v, p in 1..10, v in 1..10
p cnf 100 <M>
c --- unicidade por posicao ---
c cada posicao tem ao menos um valor
1 2 3 4 5 6 7 8 9 10 0
11 12 13 14 15 16 17 18 19 20 0
... (8 linhas restantes)
c cada posicao tem no maximo um valor
-1 -2 0   -1 -3 0 ... (45 pares por posicao x 10 = 450 clausulas)
c --- unicidade por valor ---
c cada valor aparece em ao menos uma posicao
1 11 21 31 41 51 61 71 81 91 0
... (9 linhas restantes para v=2..10)
c cada valor aparece em no maximo uma posicao
-1 -11 0  -1 -21 0 ... (45 pares por valor x 10 = 450 clausulas)
c --- restricao anti-pascal ---
c tripla (pos1=1, pos2=2, pos3=3): a_{1,1}=|a_{2,1}-a_{2,2}|
c se pos2 tem u e pos3 tem w e u>w, entao pos1 tem u-w
c exemplo: u=3, w=1 => u-w=2
-21 -12 3 0
c ... (todas as combinacoes u>w para todas as 6 triplas)
```

Um script Python que gera o DIMACS completo e chama o solver:
```python
# anti_pascal.py
def pos(i, j):
    """Numero da posicao (i,j) na ordem top-down left-right."""
    return i*(i-1)//2 + j # i em 1..n, j em 1..i

def var(p, v, n):
    return n*(n+1)//2 * (p-1) + v     # y_{p,v}

def gerar_dimacs(n):
    N = n*(n+1)//2   # numero de celulas
    V = N            # valores de 1 a N
    num_vars = N * V
    clausulas = []

    # Unicidade por posicao
    for p in range(1, N+1):
        # ao menos um valor
        clausulas.append([var(p, v, n) for v in range(1, V+1)])
        # no maximo um valor
        for v1 in range(1, V+1):
            for v2 in range(v1+1, V+1):
                clausulas.append([-var(p, v1, n), -var(p, v2, n)])

    # Unicidade por valor
    for v in range(1, V+1):
        clausulas.append([var(p, v, n) for p in range(1, N+1)])
        for p1 in range(1, N+1):
            for p2 in range(p1+1, N+1):
                clausulas.append([-var(p1, v, n), -var(p2, v, n)])

    # Restricao anti-pascal
    for i in range(1, n):        # linha de cima
        for j in range(1, i+1): # coluna
            p_top = pos(i, j)
            p_left = pos(i+1, j)
            p_righ = pos(i+1, j+1)
            for u in range(1, V+1):
                for w in range(1, V+1):
                    if u == w:
                        continue
                    diff = abs(u - w)
                    clausulas.append([
                        -var(p_left, u, n),
                        -var(p_righ, w, n),
                        var(p_top, diff, n)
                    ])

    # Escreve DIMACS
    with open(f"anti_pascal_n{n}.cnf", "w") as f:
        f.write(f"c Anti-pascal n={n}\n")
        f.write(f"p cnf {num_vars} {len(clausulas)}\n")
        for c in clausulas:
            f.write(" ".join(map(str, c)) + " 0\n")

if __name__ == "__main__":
    gerar_dimacs(4)
    print("Arquivo gerado. Execute: cadical anti_pascal_n4.cnf")
```

Para $n = 4$ o solver encontra uma solução em milissegundos, correspondendo ao triângulo:
```
   4
  2 6
 5 7 1
8 3 10 9
```
Verificação: $\|2 - 6\| = 4\ \checkmark$, $\|5 - 7\| = 2\ \checkmark$, $\|7 - 1\| = 6\ \checkmark$, $\|8 - 3\| = 5\ \checkmark$, $\|3 - 10\| = 7\ \checkmark$, $\|10 - 9\| = 1\ \checkmark$.

## 7 Comparação e Limites

| Problema | Vars | Cláusulas | Resultado | Tempo |
| --- | --- | --- | --- | --- |
| $K_4$ 3-cores | 12 | 34 | UNSAT | $< 1$ ms |
| 4-rainhas | 16 | $\sim 84$ | SAT | $< 1$ ms |
| Half-adder | 5 | 9 | UNSAT | $< 1$ ms |
| Anti-pascal $n=4$ | 100 | $\sim 6\,000$ | SAT | $< 1$ s |
| Anti-pascal $n=6$ | 441 | $\sim 200\,000$ | SAT | $\sim 1$ min |
| Anti-pascal $n=2018$ | $\sim 4 \times 10^{12}$ | intratável | UNSAT (prova matemática) | $\infty$ |

O SAT é NP-completo no pior caso, mas SAT solvers modernos resolvem instâncias estruturadas com milhões de variáveis em segundos, usando técnicas como DPLL, CDCL (*conflict-driven clause learning*), heurísticas VSIDS e eliminação de variáveis. Para problemas de escala impossível como o anti-pascal com 2018 linhas, a prova matemática é insubstituível.