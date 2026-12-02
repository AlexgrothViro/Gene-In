# Publicação do motor Gene-In 2.1.0

## Meta da primeira release

Arquivar no Zenodo a versão 2.1.0 do motor, com o código identificado por um commit inicial sem pais. O Builder 1.0.2 e o Desktop 0.2.0 terão suas próprias decisões de publicação. Os testes sustentam a distribuição de uma ferramenta de pesquisa para triagem de sequências candidatas. Sensibilidade, especificidade e desempenho em amostras reais continuam em aberto.

## Fonte e conferência da candidata

A referência interna é a árvore `e7c3751f6ddd1b46345020600876698a5541c036` do commit `c4da44a796dd8da983497a41910dbda1d8698bce`, que inclui os PRs #21 e #22. Conferir a diferença entre essa árvore e a candidata de publicação. Preservar a atribuição de autoria, a licença e os avisos de terceiros.

1. Preparar um repositório vazio no destino acordado. O endereço final previsto nos READMEs e no `CITATION.cff` é `AlexgrothViro/Gene-In`. Confirmar a identidade do repositório antes de qualquer mudança de visibilidade.
2. Enviar somente a branch com o commit inicial revisado. Conferir autoria, endereço de commit, branches, tags, arquivos e registros históricos incluídos na árvore pública. A privacidade das cópias antigas deve ser tratada em seus próprios repositórios.
3. Conferir a versão e o SHA no checkout e no pacote. Guardar o resultado do CI do SHA final. O CI da referência de origem passou, e a auditoria sintética original e a regressão reduzida devem ser registradas separadamente.
4. Conferir a data real de lançamento em `CITATION.cff`, os links e o canal de relato privado indicado no `SECURITY.md`. Conferir as permissões de escrita de Actions, os alertas de dependências e os metadados do repositório.
5. Com a aprovação para tornar a candidata pública, habilitar o repositório correto no Zenodo e conferir a integração antes de publicar a release. A página de integração permite sincronizar os repositórios. Usar o `CITATION.cff` para os metadados.
6. Criar a tag anotada `v2.1.0` no SHA final verificado, com identidade de autoria revisada. Publicar as notas de `docs/desenvolvimento/notas-release-v2.1.0.md` e os pacotes conferidos com SHA-256.
7. Após o depósito, conferir a versão e o conteúdo no Zenodo. Registrar o DOI da versão e o DOI do conceito no `CITATION.cff` e o badge nos READMEs em commit posterior. Manter a tag imutável.

[Integração com o Zenodo](https://help.zenodo.org/docs/github/enable-repository/) · [Arquivamento da release](https://help.zenodo.org/docs/github/archive-software/github-upload/)

## Entregas posteriores

- **Builder 1.0.2.** A versão da fonte usada no Desktop corresponde à árvore do PR #61. Na publicação com histórico limpo, atribuir a tag da 1.0.2 à árvore da versão revisada. Os marcos internos 1.0.0 (`5b507f6`), 1.0.1 (`cbcfb0a`) e 1.0.2 (`d1c61b8`) identificam conteúdos distintos. Preservar essa distinção ao documentar versões anteriores.
- **Desktop 0.2.0.** Guardar o instalador e os hashes do build manual, executar as duas seções de aceite Windows e documentar a decisão sobre Authenticode antes de liberar o aplicativo. Preparar uma origem pública com histórico limpo.
- **Ambiente.** A revisão do lock conda e a atualização das dependências sinalizadas têm impacto na reprodutibilidade e na preparação do Desktop. Revisar os avisos e os hashes na manutenção seguinte. Registrar separadamente qualquer problema que altere a decisão sobre a 2.1.0.
