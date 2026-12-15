# Citação e atribuição

O autor e titular dos direitos do Gene-In é **Alexsander Groth** (ORCID 0009-0000-3766-6293). Quando houver trabalho acadêmico associado, cite-o junto com o software.

## Referência do software

Para esta versão, use:

> Groth, Alexsander. *Gene-In: recovery and review of candidate viral sequences from sequencing reads*. Versão candidata 2.1.1. Commit: informe o da cópia usada, que está em `SOURCE_COMMIT` e em `genein --version`.

Use `git rev-parse HEAD` no checkout ou a primeira linha de `SOURCE_COMMIT` no pacote. `genein --version` exibe a versão do programa; `VERSION` (`2.0.0-alpha.2`) identifica o contrato Evidence. `candidate_version` em `RELEASE.json` descreve a candidata histórica do Motor.

Os metadados estão no [CITATION.cff da fonte Git](../CITATION.cff). Acrescente a data de acesso quando for relevante. A versão 2.1.1 está em revisão. A data da versão 2.1.0 não se aplica à candidata. Cite separadamente trabalhos associados e ferramentas de terceiros com referências verificadas.

## O que registrar no método

| Item | Registro necessário |
|---|---|
| Software | Gene-In `2.1.1`, commit exato e origem da fonte/pacote |
| Contrato de resultado | Evidence `2.0.0-alpha.2` |
| Políticas | `fragment_recovery_20_100_v1` e `scientific_review_20261202_v1` |
| Ambiente | Plataforma, locks e versões das ferramentas efetivamente usadas |
| Entradas | Identificadores, tipo da biblioteca, comprimento dos reads e hashes dos arquivos |
| Pré-processamento | QC, adaptadores, filtro do hospedeiro, referência/accession e índice |
| Montagem e busca | Montador ou MULTI, parâmetros e perfis resolvidos, threads e controles |
| Bancos | Fonte, consulta, accessions/versões, data, composição, hashes, manifestos e labels de competição |
| Resultados | Identificador da execução, estado técnico, artefatos e critérios de revisão humana |

Cite separadamente as ferramentas e os dados de terceiros conforme suas próprias recomendações. O inventário de [componentes e licenças](../THIRD_PARTY_NOTICES.md) ajuda a identificar o ambiente, mas não substitui as referências bibliográficas originais de cada ferramenta.

## Texto de método a adaptar

> As sequências candidatas foram recuperadas e organizadas para triagem humana com Gene-In 2.1.1 (Alexsander Groth; cite o commit utilizado), usando o commit e os parâmetros registrados na proveniência da execução. `provenance.json` e `execution.json` trazem `software_version` e `source_commit`. O campo `pipeline_version` continua sendo o contrato Evidence `2.0.0-alpha.2`, não a versão do programa. O fluxo empregou o contrato Evidence 2.0.0-alpha.2, a política fragment_recovery_20_100_v1 e a revisão scientific_review_20261202_v1. Bancos, controles, pré-processamento e montadores foram documentados por execução. Similaridade, disponibilidade de candidatos e bases alinhadas foram interpretadas separadamente de confirmação de origem viral e atribuição definitiva de espécie.

Complete esse texto com os dados reais do experimento. Não declare etapas que não foram executadas, como filtro de hospedeiro, suporte por reads ou competição. A [validação científica](validacao.md) explica os limites das afirmações sustentadas pela entrega.

## Licença

O Gene-In é distribuído sob a **GNU General Public License v3.0 ou posterior** (GPL-3.0-or-later). Ela permite usar, estudar, modificar e redistribuir o programa, inclusive versões modificadas, desde que estas continuem sob a mesma licença e com o código-fonte disponível. Veja [LICENSE](../LICENSE). Versões anteriores à mudança de licença foram distribuídas sob a Gene-In Limited Public Use License v1.0, registrada no histórico do Git.
