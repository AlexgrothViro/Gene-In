# Gene-In — resumo do Motor 2.1.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/produto-motor-dark.svg">
  <img alt="Gene-In Motor · Linux e WSL2 · v2.1.1" src="docs/assets/produto-motor-light.svg" width="236" height="24">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/status-candidata-dark.svg">
  <img alt="Publicado · v2.1.1" src="docs/assets/status-candidata-light.svg" width="240" height="24">
</picture>

Motor de linha de comando e painel web local para Linux `x86_64` e Ubuntu no WSL2. Organiza sequências candidatas para revisão humana. A [documentação principal](README.md) também está em português.

**Publicado** como `v2.1.1` em 14/12/2026 (tag `v2.1.1`). O commit da tag está na primeira linha de `SOURCE_COMMIT` dentro do arquivo *Source code* da release, e `git rev-parse HEAD` mostra o mesmo valor em quem clonou a tag. Consulte **[Começar](docs/COMECAR.md)**.

`genein --version` informa a versão do software `2.1.1`. `SOURCE_COMMIT`, gravado por `scripts/ops/build_release.py` no pacote, informa o commit da fonte. `VERSION` (`2.0.0-alpha.2`) identifica o esquema Evidence.

O Motor aceita saídas do Builder `1.0.0`, `1.0.1`, `1.0.2`, `1.1.0`, `1.1.1` e `1.1.2` via `--builder-dir`.

**Em espera.** A revisão dos critérios de cobertura, especificidade e controles com suporte zero continua pendente. O código `DETECTED` exige revisão humana.

**Em desenvolvimento.** Remapeamento e comparação competitiva (decoy) permanecem opcionais e experimentais. Consulte as [pendências de interpretação](docs/validacao.md#pendências-de-interpretação).

[Estado da validação](docs/validacao.md) · [Licença](LICENSE) · [Avisos de terceiros](THIRD_PARTY_NOTICES.md) · [Citação](docs/citacao.md) · [CITATION.cff](CITATION.cff)
