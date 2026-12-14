# AGENTS.md — Gene-In (Motor)

Escopo: motor CLI, pipeline, Evidence V2 e painel local em `AlexgrothViro/Gene-In` (casa oficial a partir da `v2.1.0`).

## Engenharia e testes

- Mantenha a implementação simples, focada no pedido e sem código morto ou camadas especulativas.
- Nunca commite dados (`data/`, FASTQ, bancos BLAST/Bowtie2), credenciais ou e-mail do NCBI.
- Rode verificações proporcionais ao que mudou (`scripts/tests/`, `tests/`, testes JS do dashboard, `bash -n` em scripts `.sh`) e relate apenas o que foi de fato executado.

## Ciência vs. código

- Bugs de engenharia, contratos, UX, CLI e testes podem ser corrigidos e validados diretamente.
- Alterações em limiares, regras de classificação/veredito ou perfis científicos exigem comparação controlada antes/depois, registro documental e confirmação do autor.

## Git e entrega

- Sem burocracia de múltiplos agentes, tiers ou revisões manuais em cascata; entregue o trabalho pronto e testado.
- Evite `force push`; merges em `main`, tags e releases são permitidos quando o autor pedir fechamento.
