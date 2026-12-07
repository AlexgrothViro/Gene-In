# Gene-In — Motor de triagem metagenômica viral

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/produto-motor-dark.svg">
  <img alt="Gene-In Motor · Linux e WSL2 · v2.1.0" src="docs/assets/produto-motor-light.svg">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/status-candidata-dark.svg">
  <img alt="Candidata · ainda não publicada" src="docs/assets/status-candidata-light.svg">
</picture>

Pipeline em Linux e painel web local que recupera sequências virais candidatas a partir de leituras de sequenciamento (contigs, fragmentos curtos de **20–100 pb** e resgate de leituras) e as organiza com proveniência para revisão humana.

[Resumo / Espelho PT-BR](README.pt-BR.md) · [Começar](docs/COMECAR.md) · [Documentação](docs/README.md) · [Estilo visual](docs/ESTILO.md)

## Status da versão

**Candidata · ainda não publicada** (`Gene-In 2.1.0`, repositório `https://github.com/AlexgrothViro/Gene-In`).

- **Versão do software vs. versão do esquema de resultados:** a versão do programa é **`2.1.0`** (registrada em `genein --version`, `RELEASE.json`, `CITATION.cff` e `SOURCE_COMMIT` quando empacotado por `scripts/ops/build_release.py`). O arquivo `VERSION` permanece em **`2.0.0-alpha.2`** porque identifica apenas a versão do **esquema de resultados** (contrato Evidence, preservado para compatibilidade entre relatórios).
- **Disponibilidade:** esta candidata ainda **não possui tag imutável, release publicada, arquivo ZIP de distribuição oficial, data de publicação confirmada nem DOI emitido**.
- **O que foi testado em software vs. evidência científica:** contratos JSON, regras de decisão (`scientific_review_20261202_v1`), painel web local, regressões sintéticas e ferramentas externas controladas passaram nos testes de engenharia em ambiente sintético; sensibilidade, especificidade e taxa de falsos candidatos em amostras biológicas reais **não foram medidas**.

## Começar

**[Começar: instalar no Linux/WSL2 e fazer a primeira verificação →](docs/COMECAR.md)**

Este guia é independente para linha de comando e painel local no Linux `x86_64` ou Ubuntu sob WSL2. Para referência detalhada de bancos e saídas, consulte [Uso e bancos](docs/uso-e-bancos.md).

## Requisitos

- **Plataforma:** Linux `x86_64` ou Windows `x86_64` com WSL2/Ubuntu 24.04 (macOS e ARM não são suportados).
- **Rede na instalação:** acesso à internet na primeira execução de `bash bundle/install_wsl.sh` para criar o ambiente conda fixado (~`6 GB` livres em `~/.gene-in-bundle`; mantenha a pasta-fonte no mesmo lugar após instalar).
- **Disco e memória:** recomenda-se deixar cerca de **45 GB livres** para bancos de referência e amostras maiores; a montagem exige ao menos **2 GiB de memória livre** (`8 GB` ou mais de RAM recomendados; no WSL2, ajuste `memory=` no `.wslconfig` se necessário).

## Limitações

- **Sem uso diagnóstico:** o Gene-In organiza candidatos de similaridade para triagem humana; **não decide origem viral, espécie nem diagnóstico clínico**.
- **Alcance da validação:** todas as verificações disponíveis são de engenharia e sequências sintéticas; o estudo histórico de 27 bibliotecas permanece com portão `G0.8` reprovado e não foi reclassificado ([estado da validação](docs/validacao.md)).
- **Bancos e amostras:** o código-fonte não traz bancos de referência nem leituras de exemplo prontas; o usuário escolhe e prepara seus próprios bancos com manifesto `.db-manifest.json`.
- **Integração com o Gene-In Builder:** `--builder-dir` aceita apenas saídas das versões `1.0.0`, `1.0.1` e `1.0.2` (saídas da candidata Builder `1.1.0` são recusadas).

## Licença e citação

Distribuído sob a licença **GNU General Public License v3.0 ou posterior** ([LICENSE](LICENSE)). O inventário de ferramentas integradas consta em [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Cite a versão do software realmente executada (`2.1.0`), o esquema de resultados (`2.0.0-alpha.2`), o commit exato (`git rev-parse HEAD` ou a primeira linha de `SOURCE_COMMIT`), os bancos e os parâmetros de execução. Veja [CITATION.cff](CITATION.cff) e [docs/citacao.md](docs/citacao.md) (ainda sem DOI nem data de publicação confirmada).
