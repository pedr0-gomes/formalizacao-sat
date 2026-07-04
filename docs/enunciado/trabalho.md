# Trabalho de Formalização em SAT
## Modelagem de Problemas Computacionais em Lógica Proposicional e SAT Solvers

**Disciplina: Lógica para Ciência da Computação**

**Professor:** Luis Henrique Bustamante
**Email:** luis.bustamante@ufca.edu.br

Para complementar o aprendizado em sala, proponho o desenvolvimento de um trabalho de formalização de um problema combinatório em Lógica Proposicional, com verificação experimental usando um SAT solver moderno.

O trabalho integra o conteúdo teórico do curso (formas normais, satisfatibilidade e consequência semântica) com ferramentas computacionais de uso real na indústria e na pesquisa.

O trabalho deve ser desenvolvido por equipes com no máximo 3 alunos.

Cada equipe deve entregar:
a) um relatório descrevendo a formalização e os experimentos realizados (ver Seção 4);
b) um código que gere instâncias do problema no formato DIMACS (ver Seção 2).

Um membro da equipe deve enviar um e-mail para luis.bustamante@ufca.edu.br com os nomes dos integrantes e o problema escolhido. A data limite para a entrega é **31 de agosto de 2026**.

## Escolha do Problema
A equipe deve escolher um problema da lista de problemas propostos.

| Nível    | Problema                               | Observação                                     |
| :------- | :------------------------------------- | :--------------------------------------------- |
| Simples  | Coloração de grafos (K3, K4, ciclos)   | Resultado SAT ou UNSAT esperado analiticamente |
| Simples  | N-Rainhas (N = 4, 6, 8)                | Verificar soluções conhecidas                  |
| Médio    | Sudoku 4x4 ou 9x9                      | Instâncias parcialmente preenchidas            |
| Médio    | Escalonamento de tarefas simples       | Job scheduling com janelas de tempo            |
| Avançado | Coloração de mapas reais               | Usar mapa de regiões do Brasil                 |
| Avançado | Verificação de circuito lógico         | Somador ou comparador de n bits                |

**Desafio:** Equipes que desejam propor um problema próprio devem enviar um parágrafo descrevendo o problema e a abordagem de formalização até **01 de agosto de 2026**. A aprovação é dada por escrito.

## 1 Formalização Matemática
Formalize o problema escolhido na linguagem da Lógica Proposicional, seguindo o roteiro abaixo.

1.  **Definição das variáveis proposicionais.** Defina explicitamente o conjunto de variáveis, sua interpretação e a codificação utilizada (ex.: `xi,j → N(i-1) + j`).
    *Dica:* Ao tentar uma formalização do problema, considere inicialmente uma instância pequena para entender a estrutura antes de generalizar.

2.  **Famílias de cláusulas em CNF.** Descreva cada família de cláusulas em notação matemática com sua cláusula genérica e uma justificativa de por que ela é necessária e suficiente para capturar a restrição correspondente.
    Separe as restrições em famílias nomeadas (ex.: “ao menos um”, “no máximo um”, “adjacência”).

3.  **Contagem.** Expresse o número total de variáveis e cláusulas em função dos parâmetros da instância (ex.: N, número de vértices, etc.).
    Verifique instâncias com parâmetros pequenos antes de escrever a fórmula geral.

## 2 Gerador de Instâncias DIMACS
Implemente um gerador de instâncias no formato DIMACS CNF.

1.  **Linguagem.** O código pode ser escrito em qualquer linguagem (Python, C/C++, Go, etc.), desde que seja executável na linha de comando. Recomendamos Python pela facilidade de prototipagem.

2.  **Interface.** O gerador deve receber o tamanho da instância como parâmetro e escrever o arquivo `.cnf` na saída padrão. Exemplo:
    `python gerador.py 8 > rainhas_8.cnf`

3.  **Verificação de sanidade.** O código deve checar se o número de variáveis e cláusulas declarados no cabeçalho DIMACS (`p cnf N M`) corresponde ao que foi gerado. Um erro nessa contagem faz o solver rejeitar o arquivo.

4.  **Repositório.** O código deve estar em um repositório Git (GitHub, GitLab ou similar) com histórico de commits e um README com instruções de uso. O link do repositório deve constar no relatório.

## 3 Experimentação com SAT Solver
Execute o SAT solver em instâncias de tamanhos crescentes e registre os resultados.

1.  **SAT solver sugerido.** Utilize [CaDiCaL](https://github.com/arminbiere/cadical) ou [Kissat](https://github.com/arminbiere/kissat). Ambos compilam com `make` em Linux/macOS. No Windows, recomendamos WSL.

2.  **O que registrar.** Para cada instância testada, registre no relatório:
    *   número de variáveis e cláusulas;
    *   resultado (sat ou unsat);
    *   tempo de execução (`time cadical instancia.cnf`);
    *   para instâncias sat: reconstrua e exiba a solução a partir do modelo retornado pelo solver.

3.  **Escala mínima de experimentos.**
    *   Ao menos 5 instâncias;

## 4 Relatório
O relatório deve ter entre 6 e 12 páginas (excluindo código e anexos) e conter as seguintes seções:

1.  **Introdução.** Descrição informal do problema. Por que ele é interessante do ponto de vista computacional?

2.  **Formalização.** Apresentação das variáveis, famílias de cláusulas e contagem (conforme a Questão 1). Esta é a seção mais importante do relatório.

3.  **Implementação.** Descrição das escolhas de implementação do gerador, com trechos de código comentados nas partes mais relevantes.

4.  **Experimentação.** Tabela com os resultados dos experimentos (instâncias, tempo, resultado) e exemplos de soluções reconstruídas.

5.  **Análise e conclusão.** O que os experimentos revelam sobre o comportamento do solver? A formalização foi eficiente? Existe uma formalização alternativa com menos cláusulas? Como a complexidade do problema se relaciona com o desempenho observado?

### Requisitos Adicionais (Caso queira melhorar a qualidade)

**Médio:** comparação de ao menos duas formalizações alternativas (ex.: codificação binária vs. one-hot) e análise do impacto no tempo de execução.

**Avançado:** uso da transformação de Tseitin para ao menos uma subfórmula complexa; comparação entre dois SAT solvers distintos; discussão sobre a complexidade computacional do problema.

### Critérios de Avaliação

| Critério                                        | Peso | Pontuação |
| :---------------------------------------------- | :--- | :-------- |
| Formalização matemática em FNC (Questão 1)      | 25%  | 25 pts    |
| Código gerador — correção e clareza (Questão 2) | 20%  | 20 pts    |
| Experimentação com SAT solver (Questão 3)       | 20%  | 20 pts    |
| Relatório — clareza e rigor (Questão 4)         | 15%  | 15 pts    |
| Análise crítica e conclusões                    | 10%  | 10 pts    |
| Apresentação (20 min)                           | 10%  | 10 pts    |
| **Total**                                       | **100%** | **100 pts** |

A nota da equipe é única. Em caso de desequilíbrio evidente de contribuição — verificável pelo histórico de commits do repositório — o professor poderá diferenciar as notas individualmente após conversa com a equipe.

**Prazo:** 31 de agosto de 2026.

## Referências Bibliográficas

[1] Avigad, J. “Mathematical Logic and Computation,” Cambridge University Press, 2022.

[2] Biere, A.; Heule, M.; van Maaren, H. e Walsh, T. “Handbook of Satisfiability,” IOS Press, 2021. 2ª ed.