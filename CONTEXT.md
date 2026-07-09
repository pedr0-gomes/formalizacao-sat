# CONTEXT.md — mapa do projeto

Última atualização: 2026-07-04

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
| Entregável (sai) | `docs/entrega/*` + `src/*` | relatório + gerador avaliados pelo professor |

## Onde está / próximo passo
```
Aprender ✓ → Formalizar Star Battle ✓ → Gerador DIMACS (próximo) → Experimentos SAT/UNSAT → Relatório
```
- **Aprender ✓** — CNF→SAT rodou via `/aprender`; formalizei coloração de grafos e
  Sudoku do zero e derivei a codificação mínima. Nota-sombra em `docs/aprendizado/`.
- **Formalizar Star Battle ✓** (2026-07-06, socrático) — variáveis (`N²`), 5 famílias
  de cláusulas, contagem e a redundância do `at-least-one` re-derivada. Registrado em
  `docs/construcao/formalizacao.md` (base da Seção 2 do relatório + spec do gerador).
- **Próximo: gerador DIMACS** (produção, loop guiado) — implementar a §formalização;
  recebe `N` + mapa de regiões, emite `.cnf` na saída padrão, checa `p cnf N M`.

## Decisões / pendências
- **Stack do gerador — a decidir.** Python é o natural pra emitir DIMACS; os outros
  trabalhos de uni são Java. Decisão minha, na hora de codar.
- **SAT solver — a escolher.** MiniSat / Glucose / CaDiCaL (qualquer um lê DIMACS).
- **Instâncias — construir 2–3 layouts de região** (ao menos uma SAT e uma UNSAT) pros
  experimentos. É dado, não técnica.
- ~~**Email pro professor** + confirmação do problema~~ — **resolvido por Pedro em
  2026-07-04**. Star Battle está de pé; administrativo fora do caminho crítico.

## ▶ Retomar
**Etapa [1] — Formalização ✓ concluída** (2026-07-06). Está toda em
`docs/construcao/formalizacao.md`. Próximo marco: **etapa [2] — gerador DIMACS**
(peso 20%, produção/loop guiado).

Antes de codar, duas decisões abertas (ver "Decisões / pendências"):
1. **Stack** — Python é o natural pra emitir DIMACS (rubric recomenda); decisão minha.
2. **Formato do mapa de regiões** — como a instância descreve `R_r` na entrada.

O gerador implementa a §formalização: recebe `N` + regiões, emite `.cnf` na saída
padrão, com sanidade do header `p cnf N M` (contar `M` = fórmula da §3 e conferir).
Emitir **duas variantes** (mínima / ingênua) pra validar a redundância no solver —
é o teste-oráculo da §5 e alimenta a Seção 5 do relatório.

<!-- retomar:auto:start -->
## ▶ Retomar
Começar etapa [1] — Formalização do Star Battle (peso 25%, socrático) — derivando variáveis, famílias de cláusulas e checagem de redundância do `at-least-one`.

- **Sessão (2026-07-04 11:01, auto):** sessão de orientação — Pedro pediu mapa completo do problema e da trajetória. Administrativo (email pro prof + confirmação do Star Battle) confirmado resolvido por Pedro. Nenhum artefato técnico criado; trabalho intelectual não iniciado.
- **Decisões da sessão:** administrativo resolvido; Star Battle confirmado como problema de entrega; próxima sessão abre em [1].
- **Arquivos quentes:** `docs/enunciado/trabalho.md` — rubric do prof (pesos, formato, Seção 1 define o que a formalização deve ter); `docs/aprendizado/nota-sombra-sat.md` — nota-sombra do aprender (ponto de partida para a transferência das técnicas).
- **Fila de destilação (aplicar com Pedro):** vazia
<!-- retomar:auto:end -->
