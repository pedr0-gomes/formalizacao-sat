# Problemas para Formalização em Lógica Proposicional e SAT

**Autor:** Luis Henrique Bustamante (luis.bustamante@ufca.edu.br)
**Disciplina:** Lógica para Ciência da Computação — 2026.1

Este documento reúne dois tipos de problemas formalizáveis em lógica proposicional e verificáveis por SAT solvers: puzzles lógicos clássicos (Seção 1) e problemas combinatórios da IMO (Seções 2–4). Para cada problema apresentamos o enunciado, um exemplo visual (onde aplicável), a estratégia de codificação em CNF e o tamanho das instâncias computacionalmente tratáveis.

## Sumário
1.  [Puzzles Lógicos Clássicos](#1-puzzles-logicos-classicos)
    1.1. [Sudoku e Variantes](#11-sudoku-e-variantes)
    1.2. [Puzzles de Posicionamento](#12-puzzles-de-posicionamento)
    1.3. [Puzzles de Percurso](#13-puzzles-de-percurso)
    1.4. [Puzzles de Eliminação e Preenchimento](#14-puzzles-de-eliminacao-e-preenchimento)
    1.5. [Outros Puzzles](#15-outros-puzzles)
2.  [IMO 2025](#2-imo-2025)
    2.1. [Problema 1 — Linhas Sunny](#21-problema-1--linhas-sunny)
    2.2. [Problema 6 — Cobertura Retangular](#22-problema-6--cobertura-retangular)
3.  [IMO 2024](#3-imo-2024)
    3.1. [C2 — Números Cool](#31-c2--numeros-cool)
    3.2. [C3 — Cavaleiros na Mesa Redonda](#32-c3--cavaleiros-na-mesa-redonda)
    3.3. [P5 — Turbo the Snail](#33-p5--turbo-the-snail)
    3.4. [C5 — Jogo de Geoff e Ceri](#34-c5--jogo-de-geoff-e-ceri)
    3.5. [C8 — Coloração por Inversão](#35-c8--coloracao-por-inversao)
4.  [Problemas Clássicos da IMO (1994–2018)](#4-problemas-classicos-da-imo-19942018)
    4.1. [Candidatos Excelentes](#41-candidatos-excelentes)
    4.2. [Candidatos Bons](#42-candidatos-bons)
    4.3. [Candidatos Parciais](#43-candidatos-parciais)

## 1 Puzzles Lógicos Clássicos
Os puzzles abaixo compartilham uma estrutura comum: preencher ou marcar células de uma grade finita satisfazendo restrições locais expressas por cláusulas booleanas. Para cada puzzle apresentamos o enunciado em laranja, um exemplo com instância e solução, e a codificação em CNF.

### 1.1 Sudoku e Variantes

**Problema 1 (2D-Sudoku).** Preencha cada linha, cada coluna e cada uma das duas diagonais — se indicado — com números de 1 ao tamanho da grade N.

*   **Codificação:** Variáveis `xi,j,v ∈ {0, 1}`: célula `(i, j)` contém `v`. Restrições de permutação por linha, coluna e cada diagonal. Total: `N^3` variáveis.

**Problema 2 (Chaos Sudoku).** Preencha as células de cada área com números de 1 a N. Cada número pode aparecer apenas uma vez em cada área, coluna e linha.

*   **Codificação:** Igual ao Sudoku, com restrições de bloco substituídas pelas regiões irregulares. As regiões são fornecidas como parâmetro fixo.

**Problema 3 (Killer Sudoku).** Preencha as células da grade com números de 1 a N. Cada número aparece uma vez por linha, coluna e área colorida. O canto superior esquerdo de cada área mostra a soma dos números a inserir.

*   **Codificação:** Cláusulas de Sudoku mais: soma de gaiola codificada por somador binário em CNF; distinção interna à gaiola por cláusulas at-most-one.

**Problema 4 (Kendoku (KenKen)).** Preencha as células com números de 1 a N sem repetição em linhas e colunas. Cada área delimitada indica uma operação aritmética (+, −, ×, ÷) e um resultado que os valores da área devem satisfazer (em alguma ordem).

### 1.2 Puzzles de Posicionamento

**Problema 5 (Skyline / Arranha-céus).** Existem arranha-céus em cada célula. Preencha com alturas de 1 a N sem repetição em linhas, colunas e diagonais (se indicado). Os números ao redor indicam quantos prédios são visíveis a partir dessa posição.

*   **Codificação:** Restrições de permutação mais variáveis auxiliares `visd,p ∈ {0, 1}` indicando se a posição `p` é visível a partir da borda `d`.

**Problema 6 (Batalha Naval (Battleship)).** Posicione uma frota de navios numa grade sem que se toquem (nem diagonalmente). Os números às margens indicam quantas células de navio há em cada linha e coluna.

*   **Codificação:** Variáveis `si,j ∈ {0, 1}`: célula `(i, j)` contém navio. Cláusulas de contagem por linha/coluna (somadores em CNF), não-adjacência diagonal e forma dos navios.

**Problema 7 (Batalha Estelar (Star Battle)).** Coloque exatamente uma estrela em cada linha, cada coluna e cada área da grade. Células com estrelas não devem se tocar ortogonalmente ou diagonalmente.

**Problema 8 (Árvores e Barracas (Tents and Trees)).** Ao lado de cada árvore, uma barraca deve ser colocada em célula adjacente horizontal ou verticalmente. Os números indicam a quantidade de barracas por linha ou coluna. Barracas não tocam outras barracas (nem diagonalmente).

**Problema 9 (Estrelas e Setas (Stars and Arrows)).** Coloque uma estrela em algumas células vazias. Cada seta aponta para pelo menos uma estrela ao longo de toda a sua linha, coluna ou diagonal. Os números indicam quantas estrelas há por linha/coluna.

**Problema 10 (Estrelas e Planetas (Sun and Moon)).** Coloque exatamente uma estrela e uma nuvem em cada linha e coluna. Estrelas brilham horizontal ou verticalmente sem passar por planetas ou nuvens. Cada planeta deve ser iluminado conforme indicado.

### 1.3 Puzzles de Percurso

**Problema 11 (Slitherlink).** Desenhe um laço fechado sobre as arestas da grade. Os números nas células indicam quantas das quatro arestas adjacentes fazem parte do laço. O laço não se cruza nem se ramifica.

*   **Codificação:** Variável `e ∈ {0, 1}` por aresta. Restrições numéricas por célula; grau 0 ou 2 por vértice (sem ramificação).

**Problema 12 (Masyu).** Desenhe um laço fechado passando por todos os círculos. Círculos pretos: curva de 90° na célula, continuando reto por ao menos mais uma célula. Círculos brancos: passa reto, com curva em pelo menos uma célula vizinha.

**Problema 13 (Number Link).** Ligue todos os números iguais por uma linha. As linhas são horizontais, verticais ou em ângulos de 90°. Cada célula deve ser percorrida por exatamente uma linha. As linhas não se cruzam.

**Problema 14 (Pontes (Bridges / Hashiwokakero)).** Conecte todas as ilhas por pontes horizontais ou verticais. O número em cada ilha indica quantas pontes partem dela. No máximo duas pontes entre duas ilhas. Pontes não se cruzam. Todas as ilhas conectadas.

**Problema 15 (Labirinto Mágico).** Preencha com números de 1 a N sem repetição em linhas e colunas. Percorrendo o labirinto de fora para dentro, a sequência de números encontrada deve repetir ciclicamente um padrão prescrito.

### 1.4 Puzzles de Eliminação e Preenchimento

**Problema 16 (Hitori).** Pinte células de preto de modo que: nenhum número se repita em linha ou coluna (nas células brancas); células pretas não se toquem ortogonalmente; todas as células brancas formem região conexa.

*   **Codificação:** Variável `bi,j ∈ {0, 1}`: célula preta. Cláusulas: pares duplicados na mesma linha/coluna têm ao menos um preto; não adjacência ortogonal de pretos; conectividade das células brancas.

**Problema 17 (Campo Minado / Schatzsuche).** Posicione minas (ou diamantes) em células não numeradas. O número em cada célula indica exatamente quantas das oito células vizinhas contêm uma mina/diamante.

*   **Codificação:** Variável `mi,j ∈ {0, 1}`: mina em `(i, j)`. Para cada célula numerada `(i, j)` com valor `k`: `∑(i',j')∈N(i,j) mi',j' = k` (somador em CNF).

**Problema 18 (Kakuro).** Insira dígitos de 1 a 9 nas células brancas. As somas horizontais e verticais devem coincidir com os valores dados. Dentro de cada sequência, nenhum dígito se repete.

**Problema 19 (Nonogram / Picross).** Preencha as células da grade de modo que as sequências de células pretas em cada linha e coluna correspondam aos números dados.

*   **Codificação:** Variáveis `xi,j ∈ {0, 1}`: célula `(i, j)` é preta. Cláusulas para garantir que as sequências de células pretas correspondam aos números dados para cada linha e coluna.

**Problema 20 (Light Up / Akari).** Coloque lâmpadas em algumas células vazias de modo que toda a grade seja iluminada. Lâmpadas iluminam horizontal e verticalmente até encontrar uma célula preta. Células numeradas indicam quantas lâmpadas adjacentes (ortogonalmente) existem.

*   **Codificação:** Variáveis `li,j ∈ {0, 1}`: lâmpada em `(i, j)`. Cláusulas para garantir que todas as células brancas sejam iluminadas e que as células numeradas tenham o número correto de lâmpadas adjacentes.

### 1.5 Outros Puzzles

**Problema 21 (Set).** Encontre conjuntos de três cartas que formam um 
set. Um set é um conjunto de três cartas onde, para cada uma das quatro características (cor, forma, preenchimento, número), as cartas são todas iguais ou todas diferentes.

*   **Codificação:** Variáveis `ci,j,k ∈ {0, 1}`: carta `i` tem característica `j` com valor `k`. Cláusulas para definir as regras de um set.

**Problema 22 (Nonograms 3D).** Extensão do Nonogram para três dimensões. Preencha as células de um cubo 3D de modo que as sequências de células pretas em cada linha, coluna e profundidade correspondam aos números dados.

*   **Codificação:** Variáveis `xi,j,k,l ∈ {0, 1}`: célula `(i, j, k)` é preta. Cláusulas para garantir as sequências de células pretas em todas as três dimensões.

## 2 IMO 2025

### 2.1 Problema 1 — Linhas Sunny

### 2.2 Problema 6 — Cobertura Retangular

## 3 IMO 2024

### 3.1 C2 — Números Cool

### 3.2 C3 — Cavaleiros na Mesa Redonda

### 3.3 P5 — Turbo the Snail

### 3.4 C5 — Jogo de Geoff e Ceri

### 3.5 C8 — Coloração por Inversão

## 4 Problemas Clássicos da IMO (1994–2018)

### 4.1 Candidatos Excelentes

### 4.2 Candidatos Bons

### 4.3 Candidatos Parciais