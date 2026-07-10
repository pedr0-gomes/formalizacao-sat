# CONTEXT.md — mapa do projeto

Última atualização: 2026-07-10

## O que é este projeto
Trabalho de **Lógica para CC** (2026.1): formalizar **Star Battle** em lógica
proposicional, gerar instâncias em **DIMACS CNF**, decidi-las num **SAT solver** e
entregar **relatório + código gerador**. Solo. Prazo **31/08/2026**. Objetivo real:
**consolidar** técnica de formalização já dominada — não aprender técnica nova.

Este arquivo é o **mapa magro**: rotula os artefatos, diz onde o trabalho está e qual
o próximo passo. O conteúdo gordo vive nos docs apontados. (Método: `~/.claude/CONTEXT.md`.)

## O problema e por que ele
**Star Battle (P7 da lista):** colocar exatamente uma estrela por linha, por coluna e
por região; estrelas não se tocam (nem na diagonal).

Escolhido por ser a **síntese de duas técnicas que já dominei**, sem introduzir
nenhuma terceira:
- *exatamente-um por linha/coluna/região* — do **Sudoku** (`at-least-one` + `at-most-one`);
- *exclusão de par adjacente* (`¬s_a ∨ ¬s_b` na vizinhança-rei) — da **coloração de grafos**.

Sem somador (não é "exatamente-k"), sem conectividade. Bônus de consolidação: o corte
de redundância do Sudoku (dispensar o `at-least-one`) **transfere de forma diferente**
— re-derivado em 2026-07-06 (ver `docs/construcao/formalizacao.md` §4). No Sudoku a
âncora era **externa** (a restrição de célula), e os 3 `at-least-one` de escopo caíam.
No Star Battle não há restrição de célula → um `at-least-one` é **promovido a âncora**
e fica; caem só **2 de 3**. O argumento literal do Sudoku quebra, a conclusão sobrevive
por contagem cruzada entre eixos. (A hipótese de 2026-07-04 — "o corte não vale aqui" —
estava errada; o corte vale, com um pedágio de uma família.)

## Layout (pastas por natureza)
```
/  (raiz = governança + mapa)   CLAUDE.md · CONTEXT.md · .gitignore
docs/
├── enunciado/    trabalho.md                         (entra de fora: o que entregar + prazo)
├── referencia/   lista-problemas.md ·
│                 formalizacao-proposicional.md       (fontes reusáveis p/ outros problemas)
├── aprendizado/  nota-sombra-sat.md                  (privado, gitignored — minhas palavras)
├── construcao/   (bancada: formalização + plano de experimentos)    [nasce aqui]
└── entrega/      (relatório + instâncias .cnf + saídas do solver)   [sai pro professor]
src/              (gerador de instâncias DIMACS)                      [nasce aqui]
```
Agrupa por **natureza do artefato**, não por etapa. Pastas nascem quando ganham
conteúdo. `docs/aprendizado/` é gitignored: a nota-sombra é minha, não é entregável.

## Mapa de artefatos → papel
| Natureza | Arquivo | Papel |
|---|---|---|
| Enunciado (entra de fora) | `docs/enunciado/trabalho.md` | rubric: o que entregar, prazo, formato DIMACS |
| Referência reusável | `docs/referencia/lista-problemas.md` | catálogo dos 22 puzzles + IMO — fonte se eu quiser outro problema |
| Referência reusável | `docs/referencia/formalizacao-proposicional.md` | material do prof: CNF/DNF, DIMACS, Tseitin, SAT solvers |
| Aprendizado (privado) | `docs/aprendizado/nota-sombra-sat.md` | nota-sombra do `/aprender` nas minhas palavras (7 blocos) |
| Governança | `CLAUDE.md`, `CONTEXT.md` | o "como", não um bloco |
| Entregável (sai) | `docs/entrega/*` | relatório + instâncias `.cnf` + saídas do solver |
| Entregável (sai) | `src/gerador.py` | gerador DIMACS — recebe grid `.txt`, emite CNF na stdout |

## Onde está / próximo passo
```
Aprender ✓ → Formalizar Star Battle ✓ → Gerador DIMACS ✓ → Experimentos SAT/UNSAT (próximo) → Relatório
```
- **Aprender ✓** — CNF→SAT rodou via `/aprender`; formalizei coloração de grafos e
  Sudoku do zero e derivei a codificação mínima. Nota-sombra em `docs/aprendizado/`.
- **Formalizar Star Battle ✓** (2026-07-06, socrático) — variáveis (`N²`), 5 famílias
  de cláusulas, contagem e a redundância do `at-least-one` re-derivada. Registrado em
  `docs/construcao/formalizacao.md` (base da Seção 2 do relatório + spec do gerador).
- **Gerador DIMACS ✓** (2026-07-10, loop guiado) — `src/gerador.py`; recebe grid N×N
  de IDs em `.txt`, emite DIMACS CNF na saída padrão. Validado no kissat com grid 4×4.
- **Próximo: experimentos SAT/UNSAT** — construir 2–3 instâncias reais de Star Battle
  (ao menos uma SAT e uma UNSAT), rodar no kissat, registrar saída e análise.

## Decisões / pendências
- ~~**Stack do gerador**~~ — **Python** (decidido 2026-07-09).
- ~~**Formato do mapa de regiões**~~ — **grid N×N de IDs em `.txt`** (decidido 2026-07-09). Cada linha tem N inteiros separados por espaço; o ID da região é o valor da célula.
- ~~**SAT solver — a escolher.**~~ — **kissat** (decidido 2026-07-10). `sudo apt install kissat`; uso: `python3 src/gerador.py grid.txt | kissat`.
- **Instâncias — construir 2–3 layouts de região** (ao menos uma SAT e uma UNSAT) pros
  experimentos. É dado, não técnica.
- ~~**Email pro professor** + confirmação do problema~~ — **resolvido por Pedro em
  2026-07-04**. Star Battle está de pé; administrativo fora do caminho crítico.

## ▶ Retomar
**Etapa [3] — Experimentos SAT/UNSAT.**

Gerador concluído em `src/gerador.py`. Kissat instalado. Comando:
`python3 src/gerador.py <grid.txt> | kissat`

**O que falta para os experimentos:**
- Construir 2–3 grids reais de Star Battle em `docs/construcao/` (arquivo `.txt`)
- `docs/construcao/grid_4x4.txt` já existe — 4 regiões 2×2, deu SAT; serve de baseline.
- Para UNSAT: colocar duas regiões inteiramente na mesma coluna (ambas precisam de estrela
  naquela coluna → viola at-most-one por coluna). Exemplo: regiões 1 e 2 só em coluna 1.
- Registrar saída do kissat: resultado, modelo decodificado, `conflicts` e `process-time`
- Comparar instâncias (dificuldade, tamanho)
