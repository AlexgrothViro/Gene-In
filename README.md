# Gene-In Motor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/produto-motor-dark.svg">
  <img alt="Gene-In Motor · Linux e WSL2 · v2.1.1" src="docs/assets/produto-motor-light.svg" width="236" height="24">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/status-candidata-dark.svg">
  <img alt="Publicado · v2.1.1" src="docs/assets/status-candidata-light.svg" width="240" height="24">
</picture>

Motor de linha de comando com painel web local para Linux e WSL2. Organiza sequências virais candidatas para revisão humana e inclui uma rota de busca de fragmentos de 20–100 pb.

## Qual produto usar

- **Gene-In Desktop** (aplicativo para Windows): para quem não usa o terminal. Instala e abre o mesmo motor dentro do WSL2 (o Linux do Windows).
- **Gene-In Motor** (esta fonte): para quem trabalha no terminal do Linux ou do Ubuntu no WSL2, ou quer rodar lotes e scripts.
- **Gene-In Builder** (opcional): monta as leituras antes, em outra etapa. O Motor lê a pasta de saída do Builder com `--builder-dir`.

## Status da versão

**Publicado** como `v2.1.1` em 14/12/2026 (tag `v2.1.1`). Baixe a fonte pela release `v2.1.1` do repositório `AlexgrothViro/Gene-In` no GitHub (ou `git clone --branch v2.1.1`) e confira o commit com `git rev-parse HEAD` ou com `genein --version`. A `v2.1.0`, de 14/12/2026 (commit `7b409524df960bfb36c13f9ffcc0f42b8b94304b`), continua disponível.

## Começar

**[Começar no Linux ou WSL2](docs/COMECAR.md)**. Confira a identidade da fonte e faça as verificações de ambiente e de abertura do painel.

[Documentação](docs/README.md) · [Estilo visual](docs/ESTILO.md) · [Resumo em português](README.pt-BR.md)

## Requisitos

- **Sistema.** Linux `x86_64` ou Windows `x86_64` com Ubuntu 24.04 no WSL2.
- **Rede e ambiente.** Internet na primeira instalação. Reserve cerca de **6 GB** para o ambiente e mantenha a fonte no mesmo local depois de executar `bash bundle/install_wsl.sh`.
- **Disco e memória.** Cerca de **45 GB livres** em disco para bancos de referência e amostras maiores. A montagem exige **2 GiB de memória livre**. Recomenda-se ao menos **8 GB de RAM** no computador.

## Limitações

**Em espera.** A revisão dos critérios de cobertura, especificidade e controles com suporte zero continua pendente. O código `DETECTED` exige revisão humana.

**Em desenvolvimento.** Remapeamento e comparação competitiva (decoy) permanecem opcionais e experimentais. Consulte as [pendências de interpretação](docs/validacao.md#pendências-de-interpretação).

- **Identidade.** `genein --version` e `RELEASE.json` identificam o software `2.1.1`. `SOURCE_COMMIT`, gravado no pacote por `scripts/ops/build_release.py`, registra o SHA da fonte. `VERSION` (`2.0.0-alpha.2`) identifica o esquema Evidence.
- **Integração.** `--builder-dir` aceita saídas do Builder `1.0.0`, `1.0.1`, `1.0.2`, `1.1.0`, `1.1.1` e `1.1.2`. A pasta precisa ter `manifesto_execucao.json` e `resumo.json`, que o Builder grava ao concluir.
- **Validação.** Contratos, interface e regressões sintéticas são verificações de software. O portão histórico `G0.8` continua reprovado. A recuperação de 20–100 pb, a sensibilidade, a especificidade e a taxa de falsos candidatos em amostras reais seguem sem estimativa para esta versão. A triagem apoia revisão humana em pesquisa. Consulte o [estado da validação](docs/validacao.md).
- **Bancos.** O pacote não traz bancos de referência. Prepare o banco antes da primeira análise, pelo painel ou pela linha de comando. Consulte [Uso e bancos](docs/uso-e-bancos.md).

## Licença e citação

Licença [GNU General Public License v3.0 ou posterior](LICENSE). Consulte os [avisos de terceiros](THIRD_PARTY_NOTICES.md).

Cite a versão `2.1.1` e o SHA da fonte utilizada. Veja [como citar](docs/citacao.md) e o [CITATION.cff](CITATION.cff).
