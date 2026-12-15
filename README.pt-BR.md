# Gene-In — resumo do Motor 2.1.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/produto-motor-dark.svg">
  <img alt="Gene-In Motor · Linux e WSL2 · v2.1.1" src="docs/assets/produto-motor-light.svg" width="236" height="24">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/status-candidata-dark.svg">
  <img alt="Candidata · ainda não publicada" src="docs/assets/status-candidata-light.svg" width="240" height="24">
</picture>

Motor de linha de comando e painel web local para Linux `x86_64` e Ubuntu no WSL2. Organiza sequências candidatas para revisão humana. A [documentação principal](README.md) também está em português.

**Candidata · ainda não publicada** (`2.1.1`). A versão pública anterior é a [2.1.0](https://github.com/AlexgrothViro/Gene-In/releases/tag/v2.1.0). Para identificar esta candidata, registre o commit da cópia utilizada.

`genein --version` informa a versão do software `2.1.1`. `SOURCE_COMMIT`, gravado por `scripts/ops/build_release.py` no pacote, informa o commit da fonte. `VERSION` (`2.0.0-alpha.2`) identifica o esquema Evidence.

O Motor aceita saídas do Builder `1.0.0`, `1.0.1`, `1.0.2`, `1.1.0`, `1.1.1` e `1.1.2` via `--builder-dir`.

**Em espera.** A revisão abrange a cobertura local e genômica, a especificidade em múltiplas regiões e os controles com suporte zero. O código `DETECTED` designa um candidato para revisão humana.

**Em desenvolvimento.** O remapeamento e a comparação competitiva (*decoy*) são opcionais e experimentais. Consulte o [guia de leitura dos resultados](docs/leitura-dos-resultados.md) e as [limitações científicas](docs/validacao.md).

[Estado da validação](docs/validacao.md) · [Licença](LICENSE) · [Avisos de terceiros](THIRD_PARTY_NOTICES.md) · [Citação](docs/citacao.md) · [CITATION.cff](CITATION.cff)
