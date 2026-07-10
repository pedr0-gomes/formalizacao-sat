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
Aprender ✓ → Formalizar ✓ → Gerador ✓ → Experimentos ✓ → Relatório ✓ → Publicar + Apresentação (próximo)
```
- **Aprender ✓** — CNF→SAT rodou via `/aprender`; formalizei coloração de grafos e
  Sudoku do zero e derivei a codificação mínima. Nota-sombra em `docs/aprendizado/`.
- **Formalizar Star Battle ✓** (2026-07-06, socrático) — variáveis (`N²`), 5 famílias
  de cláusulas, contagem e a redundância do `at-least-one` re-derivada. Registrado em
  `docs/construcao/formalizacao.md` (base da Seção 2 do relatório + spec do gerador).
- **Gerador DIMACS ✓** (2026-07-10, loop guiado) — `src/gerador.py`; recebe grid N×N
  de IDs em `.txt`, emite DIMACS CNF na saída padrão. Validado no kissat com grid 4×4.
- **Experimentos SAT/UNSAT ✓** (2026-07-10) — 5 instâncias (3 SAT + 2 UNSAT; N=4,5,6).
  Análise em `docs/construcao/experimentos.md`. CNFs em `docs/entrega/instancias/`,
  saídas em `docs/entrega/saidas/`.
- **Relatório ✓** (2026-07-10) — `docs/entrega/relatorio.md` + `relatorio.pdf`, 9 páginas.
  5 seções conforme enunciado. Repositório: https://github.com/pedr0-gomes/formalizacao-sat

## Decisões / pendências
- ~~**Stack do gerador**~~ — **Python** (decidido 2026-07-09).
- ~~**Formato do mapa de regiões**~~ — **grid N×N de IDs em `.txt`** (decidido 2026-07-09). Cada linha tem N inteiros separados por espaço; o ID da região é o valor da célula.
- ~~**SAT solver — a escolher.**~~ — **kissat** (decidido 2026-07-10). `sudo apt install kissat`; uso: `python3 src/gerador.py grid.txt | kissat`.
- ~~**Instâncias — construir 2–3 layouts de região**~~ — **5 instâncias criadas (2026-07-10)**:
  grid_01_4x4_sat, grid_02_4x4_unsat, grid_03_5x5_sat, grid_04_5x5_unsat, grid_05_6x6_sat.
- ~~**Email pro professor** + confirmação do problema~~ — **resolvido por Pedro em
  2026-07-04**. Star Battle está de pé; administrativo fora do caminho crítico.

## ▶ Retomar
**Próxima sessão — fechar tudo (só restará a apresentação):**
1. Criar `README.md` com instruções de uso (exigido pelo enunciado, §2 item 4)
2. Commitar tudo que está unstaged (grids, experimentos, relatório, PDF, CONTEXT.md)
3. Push para https://github.com/pedr0-gomes/formalizacao-sat

**Depois disso:** só falta a apresentação (20 min, 10% da nota).

<!-- retomar:auto:start -->
## ▶ Retomar
Próxima sessão fecha tudo: criar README.md, fazer os commits organizados e push para https://github.com/pedr0-gomes/formalizacao-sat — depois só a apresentação.

- **Sessão (2026-07-10 10:17, auto):** Criados 5 grids de experimento, rodado kissat em todos, escrita análise em `docs/construcao/experimentos.md`, redigido relatório completo em `docs/entrega/relatorio.md` (5 seções, enunciado cumprido) e gerado PDF `docs/entrega/relatorio.pdf` (9 páginas). CONTEXT.md atualizado refletindo Relatório ✓.
- **Decisões da sessão:** PDF sem data/path no cabeçalho, Anexo removido (só trechos de código, não o fonte completo — conforme enunciado); repositório público em https://github.com/pedr0-gomes/formalizacao-sat.
- **Arquivos quentes:** `docs/entrega/relatorio.md` — entregável principal; `docs/entrega/relatorio.pdf` — PDF final (9 p.); `docs/construcao/experimentos.md` — análise dos 5 experimentos; `CONTEXT.md` — atualizado nesta sessão.
- **Fila de destilação (aplicar com Pedro):** [README.md] criar na raiz — exigido pelo enunciado (Seção 2, item 4: "repositório Git com histórico de commits e um README com instruções de uso"); pendente para próxima sessão junto com os commits.
<!-- retomar:auto:end -->
