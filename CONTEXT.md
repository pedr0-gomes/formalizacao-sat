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
de redundância que valeu no Sudoku (dispensar o `at-least-one` porque o `at-most-one`
+ a restrição de célula o implicavam) **não vale aqui** — força re-derivar o *porquê*,
em vez de repetir a regra. (Raciocínio completo: transcrição da sessão de 2026-07-04.)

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
Aprender ✓ → Formalizar Star Battle (eu) → Gerador DIMACS → Experimentos SAT/UNSAT → Relatório
```
- **Aprender ✓** — CNF→SAT rodou via `/aprender`; formalizei coloração de grafos e
  Sudoku do zero e derivei a codificação mínima. Nota-sombra em `docs/aprendizado/`.
- **Próximo: formalizar o Star Battle** (meu, socrático) — partir da nota-sombra,
  transferir as duas técnicas, derivar as famílias de cláusulas e checar a redundância.

## Decisões / pendências
- **Stack do gerador — a decidir.** Python é o natural pra emitir DIMACS; os outros
  trabalhos de uni são Java. Decisão minha, na hora de codar.
- **SAT solver — a escolher.** MiniSat / Glucose / CaDiCaL (qualquer um lê DIMACS).
- **Instâncias — construir 2–3 layouts de região** (ao menos uma SAT e uma UNSAT) pros
  experimentos. É dado, não técnica.
- **Email pro professor** (obrigação da entrega): nome + problema escolhido para
  luis.bustamante@ufca.edu.br. Meu, a enviar.

## ▶ Retomar
Formalizar o **Star Battle** comigo (design/socrático), partindo da nota-sombra: as
duas famílias de cláusulas (exatamente-um por linha/coluna/região; não-adjacência na
vizinhança-rei) e a checagem de redundância (o `at-least-one` é dispensável aqui, como
no Sudoku, ou não?). Depois: decidir stack e esqueletar o gerador DIMACS.
