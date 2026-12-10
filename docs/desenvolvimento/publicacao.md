# Publicação do motor Gene-In 2.1.0

## Meta da primeira release

Arquivar no Zenodo a versão 2.1.0 do motor, com o código identificado por um commit verificado. O Builder e o Desktop 0.2.0 terão suas próprias decisões de publicação. Os testes sustentam a distribuição de uma ferramenta de pesquisa para triagem de sequências candidatas. Sensibilidade, especificidade e desempenho em amostras reais continuam em aberto.

## Estado em 10/12/2026

| Item | Estado |
|---|---|
| Fonte do Motor 2.1.0 | `AlexgrothViro/Gene-In`, **privado**. Histórico novo a partir do commit sem pais `e6a9b1c` (02/12/2026), árvore `fa360ba6ee84c969a9092492d35357fd7467df33`. |
| PR #1 | `revisao/motor-2.1.0-preparo-banco` → `main`, **aberto**, cabeça `e2c7143` (aceita o Builder 1.1.0). As correções do parecer do painel de 10/12/2026 estão na branch local `madrugada/motor-2.1.0-20261210`, ainda sem push. |
| Cópia pública | `AlexgrothViro/GENE-IN-2.0.0`, **público**, `main` em `c4da44a796dd8da983497a41910dbda1d8698bce` (merge do PR #22). Mesmo código da 2.1.0 de `e6a9b1c`, com quatro arquivos de documentação diferentes. Não recebeu o PR #1 nem as correções de 10/12. Também guarda o trabalho da 2.2.0 (PR #23, textos; PR #24, decoy), que não está no `Gene-In`. |
| Builder | `AlexgrothViro/genein-builder`, **privado**. Versão aceita: `1.1.0` (tag `genein-builder-1.1.0`, `0479899`). Candidata `1.1.1` no commit `c7a3121` da branch local `madrugada/correcoes-1.1.1-20261210` (sem tag nem push; a tag `genein-builder-1.1.1` é decisão do autor); o Motor já a aceita em `--builder-dir`. |
| Desktop 0.2.0 | `desktop/BASE.json` do PR #20 aponta para `c4da44a` do `GENE-IN-2.0.0`. |
| Endereço citado | `README.md`, `CITATION.cff` e `RELEASE.json` (`repository`) apontam para `AlexgrothViro/Gene-In`. |

O estado do `GENE-IN-2.0.0` acima vem do parecer do painel e do relatório de projetos de 09/12/2026; esta sessão não teve acesso de leitura a esse repositório. O estado do `Gene-In`, do PR #1 e do `genein-builder` foi conferido pela API do GitHub em 10/12/2026.

## Decisão pendente do autor: casa pública do Motor

O Motor está em dois repositórios, e cada correção precisa ser feita à mão nos dois. Antes das tags, escolher **um** repositório como casa pública e congelar o outro com uma nota que aponte para ela. A decisão é do autor; as opções e o que muda em cada uma:

### Opção A — `Gene-In` passa a ser o repositório público

- Mesclar o PR #1 (e as correções de 10/12) no `main` do `Gene-In` e tornar o repositório público.
- `README.md`, `CITATION.cff` e `RELEASE.json` já apontam para `Gene-In`: nada muda nesses endereços.
- O histórico começa em `e6a9b1c`, commit sem pais: atende à meta de publicar sem os históricos antigos. Conferir que nenhuma branch ou tag antiga com histórico privado vai junto.
- `GENE-IN-2.0.0`: congelar (arquivar) com uma nota no README apontando para `Gene-In`. Decidir se o trabalho da 2.2.0 (PR #23 e #24) é levado para o `Gene-In` antes ou depois da 2.1.0.
- Desktop: atualizar `desktop/BASE.json` para o commit do `Gene-In` que for marcado como `v2.1.0` (campos `upstream`, `commit` e `note`).

### Opção B — `GENE-IN-2.0.0` continua como repositório público

- Levar ao `GENE-IN-2.0.0` tudo o que entrou no `Gene-In` depois de `e6a9b1c`: o PR #1 inteiro e as correções de 10/12. Hoje ele está em `c4da44a`, sem essas correções.
- Trocar o endereço em `README.md`, `README.pt-BR.md`, `CITATION.cff`, `RELEASE.json` (`repository`), `docs/desenvolvimento/notas-release-v2.1.0.md` e no teste `scripts/tests/test_repository_links.py`, que lê `RELEASE.json`.
- O histórico público é o do `GENE-IN-2.0.0`; conferir se ele contém commits, autores ou arquivos que não devem ficar públicos.
- `Gene-In`: continua privado como cópia de trabalho, ou é arquivado. Novas correções passam a ser feitas só no `GENE-IN-2.0.0`.
- Desktop: `desktop/BASE.json` continua apontando para o `GENE-IN-2.0.0`, com o `commit` atualizado para a tag `v2.1.0`.

Em qualquer opção, o `genein-builder` (privado) precisa ficar público, ou ter a fonte arquivada, antes de um artigo citar o Builder.

## Checklist da publicação (depois da decisão)

1. Conferir a diferença entre a árvore a publicar e a referência interna. Preservar a atribuição de autoria, a licença e os avisos de terceiros.
2. Enviar só a branch revisada. Conferir autoria, endereço de commit, branches, tags, arquivos e registros históricos incluídos na árvore pública. A privacidade das cópias antigas é tratada em seus próprios repositórios. Confirmar a identidade do repositório antes de qualquer mudança de visibilidade.
3. Conferir a versão e o SHA no checkout e no pacote. Atualizar `repository` e remover `repository_note` do `RELEASE.json`, que descreve a pendência desta decisão. Guardar o resultado do CI do SHA final.
4. Conferir a data real de lançamento em `CITATION.cff`, os links e o canal de relato privado indicado no `SECURITY.md`. Conferir as permissões de escrita de Actions, os alertas de dependências e os metadados do repositório.
5. Com a aprovação para tornar a candidata pública, habilitar o repositório escolhido no Zenodo e conferir a integração antes de publicar a release. Usar o `CITATION.cff` para os metadados.
6. Criar a tag anotada `v2.1.0` no SHA final verificado, com identidade de autoria revisada. Publicar as notas de `docs/desenvolvimento/notas-release-v2.1.0.md` e os pacotes conferidos com SHA-256.
7. Após o depósito, conferir a versão e o conteúdo no Zenodo. Registrar o DOI da versão e o DOI do conceito no `CITATION.cff` e o badge nos READMEs em commit posterior. Manter a tag imutável.

[Integração com o Zenodo](https://help.zenodo.org/docs/github/enable-repository/) · [Arquivamento da release](https://help.zenodo.org/docs/github/archive-software/github-upload/)

## Entregas posteriores

- **Builder.** O Motor aceita `1.0.0`, `1.0.1`, `1.0.2`, `1.1.0` e a candidata `1.1.1`. A versão embutida no Desktop é a `1.1.0` (tag `genein-builder-1.1.0`, `0479899`) na `b4baf1c` do PR #20; a branch da madrugada do Desktop embute a candidata `1.1.1` (`c7a3121`). Os marcos internos 1.0.0 (`5b507f6`), 1.0.1 (`cbcfb0a`) e 1.0.2 (`d1c61b8`) identificam conteúdos distintos; preservar essa distinção ao documentar versões anteriores. Segundo o relatório de projetos de 09/12/2026, a tag `genein-builder-1.0.0` ainda não existe no GitHub.
- **Desktop 0.2.0.** Guardar o instalador e os hashes do build manual, executar as duas seções de aceite Windows e documentar a decisão sobre Authenticode antes de liberar o aplicativo. Preparar uma origem pública com histórico limpo.
- **Ambiente.** A revisão do lock conda e a atualização das dependências sinalizadas têm impacto na reprodutibilidade e na preparação do Desktop. Revisar os avisos e os hashes na manutenção seguinte. Registrar separadamente qualquer problema que altere a decisão sobre a 2.1.0.
