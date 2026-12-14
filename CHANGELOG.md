# Histórico de entregas

## 2.1.1 — 14/12/2026

Publicada no repositório `AlexgrothViro/Gene-In` (tag `v2.1.1`). O Motor aceita saídas do Builder `1.0.0`, `1.0.1`, `1.0.2`, `1.1.0`, `1.1.1` e `1.1.2`.

Correções do painel de revisão do Motor (PR #2). Nenhuma regra científica, limiar ou valor padrão mudou.

- **`--builder-dir` aceita o Builder `1.1.2`** (publicado em 14/12/2026, tag `genein-builder-1.1.2`). O changelog do Builder registra que algoritmos, limiares e formatos de saída da `1.1.1` foram mantidos; mudaram a interface, os relatórios, o guia de instalação e o identificador de versão gravado nos arquivos. Antes, uma saída da `1.1.2` parava a importação com código 2 e `BUILDER_INPUT_INVALID`.
- O laudo de uma execução com `--contigs` nomeia a montagem externa (**contigs fornecidos (--contigs)** e **montagem externa, feita fora do Gene-In**) em vez de repetir o rótulo cru `provided`.
- Quando nenhum candidato passa pelos filtros, o laudo e a exportação dizem que o resultado não exclui o vírus procurado, em vez de só mostrar a lista vazia.
- `stage_sample.sh` reconhece `.FASTQ.GZ` em maiúsculas; o executor do painel lê saída não UTF-8 sem quebrar e trata erro de disco; `validate_sample_id` recusa um identificador que não seja texto.
- O painel guarda no máximo 20 cópias de segurança da configuração, em vez de acumular uma por gravação.
- As 12 mensagens de erro da CLI que ainda estavam em inglês passaram para português.
- `bundle/install_wsl.sh` tem um espelho no GitHub para o micromamba quando `micro.mamba.pm` não responde, com o mesmo SHA-256 conferido, e aceita um pacote já baixado em `bundle/cache/micromamba.tar.bz2`.
- `make_demo_fastq.py --save-ref` grava a referência do exemplo sintético, e o [guia de começo](docs/COMECAR.md) ganhou um primeiro teste completo que roda em poucos minutos sem internet.
- O registro de parâmetros cobre os seis parâmetros do veredito e dos controles que faltavam, para que uma mudança neles apareça na validação.
- Textos da `2.1.0` publicada em dia: README, guias, `CITATION.cff`, selos de estado e as versões aceitas do Builder.

## 2.1.0 — 14/12/2026

Publicado no repositório `AlexgrothViro/Gene-In` (tag `v2.1.0`). O Motor aceita saídas do Builder `1.0.0`, `1.0.1`, `1.0.2`, `1.1.0` e `1.1.1`.

`genein --version` informa a versão e o commit da fonte em execução, inclusive quando o ambiente Python foi preparado com outra cópia do Motor.

### Correções do parecer do painel crítico de 10/12/2026

- **Lote com amostra limpa não bloqueia mais o `DETECTED` das outras (F-6, ensaio de lote da Fase A do protocolo de validação, 10/12/2026).** `evaluate_controls.py` exigia medida de suporte de **todas** as linhas do grupo (lote, alvo), inclusive das outras amostras analíticas. Uma amostra limpa não tem medida (`NA`; o zero medido só vale para controle negativo), então bastava uma no lote para todas ficarem `NOT_EVALUATED` (`MISSING_NORMALIZED_READ_SUPPORT`) e no máximo `REVIEW`. Agora a comparação usa a própria amostra e os controles negativos, como a regra documentada diz. Uma possível doadora de index hopping (que compartilha sequência do alvo) sem medida continua retendo a comparação. **Afeta o veredito** de lotes mistos: no ensaio (`LOTE_F3_MISTO`), a amostra positiva passou de `REVIEW`/`NOT_EVALUATED` para `DETECTED`/`CONTROL_NOT_DETECTED`; o lote sem amostra limpa não mudou. A regra (Regra 5) e os limiares não mudaram.
- O laudo `evidence_report.md` das execuções do Motor mostra o montador e o banco competitivo (decoy). Antes, `provenance.json` só tinha o registro plano `parameters` e o laudo dizia **Não registrado** nos dois campos. Agora o perfil de busca (`search_profile.json`) congela `effective_parameters` e `write_provenance.py` grava `effective_parameters.pipeline` (montador e `evidence.composite_db`) e `effective_parameters.evidence`, no mesmo formato do Desktop. `parameters` continua no arquivo, e proveniências antigas seguem legíveis (aparecem como **Não registrado**). Uma execução do Evidence chamada sem perfil de busca continua como **Não registrado**.
- Lote iniciado pelo painel com caminhos relativos ao projeto (`data/raw/...`) não falha mais com `manifest input does not exist`. Para cada execução, o painel grava em `results/evidence/input_manifests/<run_id>.tsv` uma cópia do manifesto conferida e com caminhos absolutos; o manifesto importado não muda (correção portada do Desktop).
- Importar um manifesto de lote inválido responde HTTP 400 com os erros por linha (`Linha 2: ...`). Antes respondia 200, e a interface adicionava a opção `undefined` e avisava "Manifesto importado: undefined". A interface também recusa uma resposta sem `manifest_id` e explica que os caminhos são relativos à pasta do Gene-In (`data/raw/...`). O botão passa a se chamar **Conferir e importar manifesto**, como no Desktop.
- `--builder-dir` exige `resumo.json` com `versao`, `status` e `leituras.pares_nao_montados`, que toda versão aceita do Builder grava ao concluir. Antes, sem `resumo.json`, a importação seguia (código 0) e pulava a conferência das contagens; agora para com código 2 e uma mensagem que pede a pasta de saída completa. Uma saída real do Builder 1.1.0 (`exemplos/pcv2_pequeno`) continua aceita.
- `--builder-dir` aceita também a candidata Builder `1.1.1`, que corrige leitura de `.GZ` maiúsculo, máscara e testes sem mudar os arquivos de saída.
- Painel em paridade com o Desktop: a atualização automática de **Acompanhar** não volta ao topo nem pisca o carregamento a cada consulta; o resultado de um lote mostra a conclusão de cada amostra, o estado do controle e os arquivos do lote (laudo, controles, rastreabilidade), sem oferecer o explorador de amostra única; o estado técnico de um lote concluído não herda o estágio individual não usado; a proveniência no explorador mostra cada parâmetro efetivo (por exemplo `effective_parameters.pipeline.assembler`) em uma linha própria; o explorador ganha **Voltar aos resultados**. A evidência graduada por amostra do Desktop (`/api/desktop/graded`) não existe no Motor e não foi portada.
- O detalhe por candidato do laudo mostra `NA` na cobertura da query quando ela não foi medida (query sem linha em `fragment_evidence` ou sem bases cobertas registradas). Antes aparecia `0/NA` e `0.000`, um zero que não foi medido. Zero medido continua `0/<tamanho>` e `0.000`.
- `scripts/legacy/ptv/fetch_fasta.sh` (alvo `make` da referência de demonstração) baixa para um temporário criado com `mktemp`, confere o FASTA e só então substitui o destino. Antes gravava direto em `data/ref/ptv_db.fa`, e um download interrompido deixava um FASTA parcial que a execução seguinte aceitava como pronto.
- Evidence com banco composto e sem `--subject-labels` grava a falha como entrada inválida (`INPUT_INVALID`) e a causa no estado da execução. Antes gravava `UNKNOWN` e o comando `false`, o que o painel mostrava como falha técnica desconhecida.
- Reconstruir um banco BLAST não apaga mais arquivos que compartilham o prefixo do banco nem as gerações anteriores. Antes, a promoção apagava todo arquivo `<prefixo>.*` fora do índice ativo, inclusive o FASTA de origem `<prefixo>.fa` ou uma tabela de rótulos guardada ao lado, e removia gerações que execuções antigas podiam referenciar. Correção portada do Desktop (`d031063`). As gerações antigas ficam em `.<nome>.generations/` até serem apagadas à mão (ver [Uso e bancos](docs/uso-e-bancos.md)).
- O grafo de evidências de uma execução do Desktop (com `hsp_evidence.tsv.gz`) guarda a tabela de HSPs descompactada e conferida pelo SHA-256. Antes o Motor lia a execução, mas gravava o `hsp_evidence.tsv` do grafo só com o cabeçalho e uma nota de sidecar ausente (correção portada do Desktop).
- Paridade com o Desktop (madrugada de 10/12): **Acompanhar** mostra as saídas parciais de uma análise cancelada; uma importação de amostra não oferece **Revisar e reexecutar**; o valor `builder` aparece como **Gene-In Builder** na revisão, no Histórico e no laudo (o JSON guarda o valor cru); a validação do FASTQ recusa qualidade fora do ASCII 33–126, como o Builder; `GENEIN_SPADES_TIMEOUT_SECONDS` (opcional, desligado por padrão) encerra um SPAdes ou metaSPAdes travado com código 124.
- O laudo de uma execução com `--builder-dir` ou `--contigs` dizia **Montador selecionado | velvet** (o padrão guardado na configuração) sem o Velvet ter rodado. O perfil de busca grava `input_mode` e o laudo mostra **Gene-In Builder (saída importada)** ou **Nenhum (contigs fornecidos)**. O log do `--builder-dir` mostra **Gene-In Builder 1.1.1 (saída importada)** no lugar de `builder:1.1.1`. O relatório mínimo diz **Perfis selecionados no manifesto**, não "executados", como no Desktop.
- `RELEASE.json` não chama mais o repositório de público (em 10/12/2026 ele é privado) e ganha `repository_note`, que registra a escolha pendente do repositório público do Motor. O checklist interno de publicação descreve o estado do `Gene-In`, do PR #1, da cópia pública `GENE-IN-2.0.0` (congelada em `c4da44a`) e do Builder `1.1.0`, e o que muda em cada opção de casa pública.
- `README.md` e `docs/COMECAR.md` mais claros para quem começa: qual produto usar (Desktop, Motor ou Builder), o que é o SHA a conferir, memória e disco separados, comandos de verificação em uma linha com o que cada um faz e um passo explícito para preparar o banco antes da primeira análise.

### Preparação do banco e comparação no painel

- O painel diferencia uma consulta sem registros, acima do limite, com contagem indisponível ou com transferência inválida. Em caso de falha, **Voltar à seleção do banco** recupera o formulário sem alterar a amostra selecionada.
- A preparação interrompe o download quando a contagem obrigatória fica indisponível ou excede o limite. Antes de substituir uma referência, confere a resposta e constrói os índices temporários. Uma falha ao ativar o índice restaura a referência anterior.
- O comparador exibe o banco competitivo configurado para cada execução. Registros antigos sem essa informação aparecem como **Não registrado**.
- A contagem e o download leem o mesmo resultado de busca (`esearch` salvo uma vez). Um banco do NCBI atualizado entre as duas consultas não aparece mais como download incompleto.
- O laudo usa os mesmos termos do comparador para o banco competitivo (**Configurado**, **Sem banco configurado**, **Não registrado**) e mostra a montagem `consensus` como **MULTI — SPAdes, metaSPAdes e Velvet**.
- Um FASTQ com `.` na sequência recebe uma mensagem própria, que pede a conversão para `N`. O painel avisa que a ordem R1/R2 só é conferida quando os cabeçalhos marcam o membro do par, e o limite do envio deixa margem para os campos do formulário.

### Regras de decisão após a revisão de 02/12/2026

Motivo: a revisão pré-lançamento de 02/12/2026 (amostra sintética suja com hospedeiro, bactéria e vírus divergente em 5%, e controle negativo sujo) mostrou o controle negativo como `DETECTED`, com bases "cobertas" por hits acidentais de 12–20 pb, e contigs virais limpos como `NON_TARGET_BEST`/`AMBIGUOUS`. Revisão científica `scientific_review_20261202_v1`; perfil `open-analysis` 3.0 → 3.1. Execuções anteriores mantêm a revisão e o perfil com que foram feitas.

| Regra | Antes (2.0.2) | Agora (2.1.0) |
|---|---|---|
| Cobertura na competição | Recusa se `|qcov alvo − qcov competidor|` > 5 pp, inclusive quando o alvo cobre mais | Recusa só se o competidor cobre mais de 5 pp além do alvo (`qcov_difference_abs_pp` fica como informação) |
| Bitscore e cobertura em conflito | `AMBIGUOUS` | `NOT_EVALUATED` com a flag `SCORE_COVERAGE_CRITERIA_NOT_MET`, como já fazia o Desktop. Não promove em nenhum dos dois casos |
| Não-alvo só um pouco à frente | `NON_TARGET_BEST` | `AMBIGUOUS` quando a diferença de bitscore é menor que a margem e a de cobertura fica na tolerância (regra do Desktop): um empate não tira o locus do veredito |
| Alvo sem competidor | Sempre `NOT_EVALUATED` | `TARGET_SPECIFIC` com a flag informativa `NO_COMPETITOR_HIT_WITH_BACKGROUND` se o banco tem `HOST`, `KNOWN_CONTAMINANT`, `NEAR_NON_TARGET_VIRUS` ou `VECTOR_ADAPTER` e a busca foi completa; senão `NOT_EVALUATED` |
| Ordem do Evidence | Loci antes da competição | Competição antes dos loci (`competitive_hits.py` só lê `fragment_evidence.tsv`) |
| Loci | Agrupados só por referência, segmento, fita e tarefa | Também por classe da query naquela referência: elegível, melhor hit não-alvo, ou alinhamento < `minimum_candidate_bp` (50 pb). Nova coluna `locus_class`; loci antigos sem ela continuam válidos |
| Status do locus | Um `NON_TARGET_BEST` em qualquer query rebaixava o locus inteiro | Segue a query que cobre mais do locus |
| Candidatos e cobertura principal | Todos os loci de alvo, inclusive hits de 12 pb e de melhor hit não-alvo | Loci a partir de 20 pb cujo melhor hit é um alvo; os demais vão para `exploratory_candidates` e `exploratory_reference_coverage` |
| Veredito | `DETECTED` sempre que havia candidato, com qualquer controle | `NO_SIGNAL` sem candidatos; `REVIEW` (`CANDIDATES_FOR_REVIEW`) quando a amostra não qualifica, sem controle validado ou só com leituras sem suporte; `DETECTED` só com amostra qualificada e controle validado |
| Qualificação da amostra | Não avaliada (`multi_locus_*` validados mas sem uso) | Um locus `TARGET_SPECIFIC` com ≥ `multi_locus_total_bp` (150 pb) ou `breadth_1x` ≥ 0,2; ou ≥ `multi_locus_minimum` (2) loci na mesma referência somando ≥ 150 pb |
| Controle validado | `CONTROL_BELOW_SAMPLE`, `CONTROL_NOT_DETECTED` e `CONTROL_NOT_APPLICABLE` | Sem `CONTROL_NOT_APPLICABLE`; `controls.uncontrolled_maximum` passa a `REVIEW` e é conferido |
| Leitura isolada | Uma leitura não montada ou resgatada podia levar a `DETECTED` | Só com ≥ `minimum_unique_templates` e ≥ `minimum_distinct_starts_shotgun` no remapeamento; senão `REVIEW` (trava de `8698c92`, agora ligada também no lote) |
| `support.minimum_unique_templates` | 3, sem uso | 2, usado na trava acima (o mesmo número do Desktop) |
| Cobertura principal sem referência elegível | 0 pb, `reference_coverage_status` `NOT_EVALUATED` | 0 pb, `NO_ELIGIBLE_REFERENCE` (igual no Desktop) |
| Cobertura com coordenadas ausentes | 0 pb, um zero que não foi medido | `null` (não medido) em `total_nonredundant_reference_bp` e em `aligned_reference_bp`, como no Desktop; o relatório mostra "não avaliado". Documentos 2.0.x com 0 continuam legíveis |

- Também: a mensagem de categoria inválida em `subject_labels` lista as categorias aceitas; o relatório mostra a qualificação da amostra e quantos loci ficaram exploratórios; o painel e as métricas de validação conhecem `REVIEW`.
- Os IDs das rodadas de validação 2–4 (`config/experimental/validation/pipeline_round*_parameter_sets.json`) mudam, porque o perfil de base agora tem 2 templates; o mapeamento é um para um.
- Novo teste com ferramentas reais, `scripts/tests/run_dirty_sample_regression.py` (em `make e2e`): na 2.0.2 a negativa saía `DETECTED` (86 pb); na 2.1.0 sai `NO_SIGNAL` (0 pb) e a positiva sai `REVIEW` com o contig viral `TARGET_SPECIFIC`. É teste de software com sequências sintéticas; não mede sensibilidade nem especificidade.
- A `2.1.0` segue em preparação, sem tag de release, data de publicação confirmada ou DOI.
- Montador efetivo: quando o roteador troca de montador (por exemplo, SPAdes falha e o Velvet monta), a tabela BLAST leva o nome do que montou (`<amostra>_k<k>_vs_db.tsv`, não mais `_spades_vs_db.tsv`) e o resumo final diz `Montador: velvet (fallback de spades)`. O Evidence já recebia o montador efetivo. Teste real: `scripts/tests/run_assembler_fallback_regression.py` (em `make e2e`).
- Avisos no topo: o resumo e o `evidence_report.md` abrem com "uso para pesquisa e triagem, não diagnóstico"; o resumo destaca `UNASSEMBLED_READS_ABOVE_LIMIT` quando o Builder tem leituras não montadas demais; o `sample_evidence.json` ganha `alerts`, com `COMPETITION_NOT_TESTED` quando nenhum candidato teve a especificidade testada (sem painel competitivo ou banco sem fundo rotulado).
- `--builder-dir` aceita também o Builder 1.0.2 (portão de memória no `indice`; produtos iguais aos da 1.0.1).
- Painel: arquivo acima de 500 MB é recusado já no navegador, com a indicação de usar "Importar por caminho", que lê o FASTQ do disco; as mensagens do servidor dizem o mesmo.

### Correções da comparação com o Desktop (09/12/2026)

A comparação regra a regra e a execução com as mesmas entradas, registradas no `RESULTADOS.md` do Gene-In Desktop, mostraram quatro defeitos no Motor que o Desktop já tinha corrigido. Eles foram corrigidos com o mesmo código do Desktop, e cada um tem um teste que falha na revisão anterior (`457873e`). O Motor também recebeu a regra nova do negativo limpo. A revisão científica (`scientific_review_20261202_v1`) e o perfil não mudaram. A decisão sobre uma revisão nova para a regra do negativo fica com o autor.

| Regra | Antes | Agora | Teste |
|---|---|---|---|
| Identidade do NCBI no BLAST (`aggregate_hsps.py`) | Com um banco montado com `-parse_seqids` sobre accessions, o `sseqid` ficava `ref\|NC_…\|`. O remapeamento abortava, os hits ficavam sem rótulo, e contigs de hospedeiro e de bactéria viravam candidatos | Os invólucros `ref`, `gb`, `emb`, `dbj`, `tpg`, `tpe` e `tpd`, com ou sem `gi\|N\|`, viram `accession.version`. Identificadores próprios com `\|` não mudam, e o campo bruto fica em `raw_fields` | `test_ncbi_subject_identity.py` |
| Controle positivo no lote (`collect_batch_metrics.py`) | Usava o maior suporte da biblioteca, de qualquer vírus | Só os loci do alvo declarado, pela referência ou pelo táxon do painel. Sem eles, fica `NA` e `NOT_QUALIFIED` | `test_batch_control_support.py` |
| Suporte não medido no lote (`collect_batch_metrics.py`, `evaluate_controls.py`) | O `0` de métrica não medida entrava como RPM 0, dava `CONTROL_NOT_DETECTED` e podia levar a `DETECTED` | Só o suporte com status `SUPPORT_AVAILABLE` é lido; o resto vira `NA`. Com `NA`, a amostra fica `NOT_EVALUATED` (`MISSING_NORMALIZED_READ_SUPPORT`), sem razão calculada. O documento continua gravando `0` | `test_batch_control_support.py`, `test_etapa5_artifacts_metrics.py` |
| Negativo limpo no lote (`collect_batch_metrics.py`) | O negativo sem locus do alvo tinha RPM 0, medido ou não | Os negativos somam os candidatos e os loci exploratórios do alvo com suporte medido. Sem locus do alvo, o `0` só vale se `blast_search_complete` for `true` e a etapa `read_remapping` estiver `done`; senão fica `NA`. Amostras e positivos contam só os candidatos | `test_batch_control_support.py` |
| Resgate com reads do SRA (`sample_steps.sh`) | O AWK tomava o spot `.1`/`.2` como marca do mate. R1 e R2 geravam cabeçalhos repetidos e a checagem de unicidade abortava o resgate | `rescue_fastq_to_fasta.py` separa os mates pelo arquivo ou pela descrição e preserva o spot. A unicidade dos `qseqid` é conferida antes de o FASTA ser usado | `test_rescue_fastq_to_fasta.py` |

Contrato de métrica não medida (achado 6 da mesma comparação): o Motor gravava `0` em métrica não medida e o validador exigia esse `0`. Por isso recusava os documentos do Desktop, que gravam `null` (`must be numeric`). Agora o Motor grava `null` e declara `metrics.unavailable_metric_encoding = "null"`, com o mesmo validador do Desktop: `0` é recusado onde o documento declara `null`, e documentos sem o campo, inclusive os gerados por esta candidata antes da mudança, continuam aceitos com `0`. O painel não converte mais `null` em zero nos gráficos, e o resumo de promoção mostra `null` (não medido) em vez de `0`. Teste: `test_cross_document_contract.py`, idêntico nos dois repositórios, com um documento de cada aplicativo; os 64 documentos das duas rodadas da comparação passam pelos dois validadores (`contrato_cruzado.py`, no Desktop).

Execuções do Desktop no painel (achado 7 da mesma comparação): o Desktop grava `fragment_evidence`, `hsp_evidence` e outras tabelas como `.tsv.gz`. O Motor procurava só `.tsv`, recusava toda execução do Desktop (`EVIDENCE_INVALID`, `missing or empty artifact: fragment_evidence.tsv`) e a página dizia "A análise não concluiu". Agora a validação, o painel, as tabelas do explorador, o relatório detalhado, a reclassificação do lote e o leitor do grafo de evidências aceitam `.tsv` ou `.tsv.gz`, com o mesmo código do Desktop. O Motor continua gravando `.tsv`. Uma tabela `.gz` é baixada como `application/gzip`, em anexo. Quando a análise terminou mas os arquivos não passam na validação, a página diz "Arquivos não validados", com a mensagem da validação e o botão Revalidar arquivos; "A análise não concluiu" fica para a execução que de fato falhou. Testes que falham em `ddca3aa`: `test_evidence_analytics.py` (tabela `.gz` e execução no formato do Desktop), `test_validate_run_artifacts_headers.py`, `tests/evidence_graph/test_mapper.py`, `test_audit_20261202.py` e o teste da página em `js_modules.test.mjs`. As 16 execuções do Desktop da comparação abrem no painel do Motor com os mesmos vereditos e as mesmas contagens que o Desktop lê. O cache de otimização da validação (`optimization_pipeline.py`) continua lendo só `.tsv`, porque só roda sobre execuções do próprio Motor.

Também: no `test_host_filter.py`, o mate R2 não-hospedeiro do dado sintético deixou de repetir o R1. A recusa de R1 e R2 idênticos está correta, e o erro era do teste.

## 2026-12-02 — entrada do Builder, parâmetros experimentais e organização da fonte

- `genein run --builder-dir` importa a pasta de saída do Gene-In Builder 1.0.0 ou 1.0.1: confere os produtos e os hashes declarados e leva contigs, fragmentos e leituras não montadas à coleta; os fragmentos restritos (< 50 pb) são contados, não buscados (PR #19). As leituras não montadas entram inteiras a partir de 20 pb, como no Gene-In Desktop (antes, só as de 20–100 pb, e as de 150 pb ficavam de fora); acima de 250.000 nenhuma é coletada e o relatório mostra `UNASSEMBLED_READS_ABOVE_LIMIT` (ajuste com `UNASSEMBLED_MAX_READS`). Elas entram no mesmo nível (`read_level`) das leituras do resgate. As leituras da amostra (`--fastq`) continuam limitadas a 20–100 pb.
- Modo experimental e de validação: limiares podem ser sobrescritos explicitamente (`--allow-modified-params` ou `GENEIN_ALLOW_TEST_PARAMS=1`), e a execução recebe o rótulo `EXPERIMENTAL_UNFROZEN_TEST`. O padrão público não muda (PR #20).
- Organização: removidos arquivos e funções sem uso (`descarte/`, `LEIA_PRIMEIRO.md`, cujo conteúdo foi para os READMEs, scripts antigos de alinhamento e árvore PTV, `build_viral_db.sh`, `validate_host_index.sh`, `freeze_validation_snapshot.py`, `route_queries.py`, dois roteiros de teste avulsos, ícones e imports mortos). Lançadores Windows com nomes sem espaço (`ATUALIZAR_GENEIN.bat`, `REMOVER_GENEIN.bat`); `config.env.example` em `config/`; configuração do pytest no `pyproject.toml`; documentos renomeados (`hospedeiro.md`, `memoria-e-disco.md`) e registros antigos em `docs/desenvolvimento/historico/`. O guia de instalação dizia que o `-m` do metaSPAdes não era ajustado; agora descreve o ajuste da 2.0.2.

## 2026-12-01 — correções da revisão de QA antes da release

- Segurança do painel: importar um FASTQ com `$(...)` ou crases no nome não executa mais comandos (o painel chama o script de staging sem `make`, e o Makefile trata os caminhos como texto literal). O painel exige uma chave de sessão por início, confere `Host`, `Origin` e `Sec-Fetch-Site`, aceita só JSON nos POST e envia CSP, `nosniff` e `X-Frame-Options`. Do Desktop vieram as conferências do prefixo `-db` do BLAST e dos caminhos do painel competitivo.
- Recursos: SPAdes e metaSPAdes sempre recebem `-m` de acordo com a memória livre (menos 1 GiB); abaixo de 2 GiB a montagem é recusada. `TMPDIR` fica dentro da saída. O remapeamento não grava mais um SAM de todas as leituras e confere o espaço antes; a saída é idêntica à anterior. O diagnóstico mede memória utilizável e o disco dos lugares certos. Instalação do ambiente, download de banco e genoma do hospedeiro conferem espaço; consulta NCBI acima de 20.000 sequências pede `DB_RETMAX` ou `DB_ALLOW_LARGE=1`.
- Robustez: entradas inválidas (R1 igual a R2, FASTQ, contigs ou lote malformados) são recusadas antes de criar a saída; falhas de entrada e de disco cheio ganham rótulos próprios; disco cheio na montagem não aciona outros montadores; o resumo de uma execução que falhou diz que é parcial; fechar o terminal ou matar o wrapper cancela a análise; um banco não é trocado durante uma análise; `db` interrompido não deixa resto nem banco misto; cancelamento no início do Evidence fecha o estado.
- Textos: validação de 20–100 pb descrita igual nos dois repositórios; caminho real do menu "Preparar banco viral"; demonstração escolhe um genoma completo; README com requisitos de memória e disco, chave de sessão, códigos JSON, Desktop e Builder; nome do repositório `Gene-In`; ORCID; SPDX nos fontes; `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` e `SECURITY.md`; `install_linux.sh` preserva o commit. CI fixado por SHA.
- Alertas de dependências do ambiente congelado e locks permanecem registrados nos documentos internos do repositório privado.

## 2026-12-01 — documentação para publicação e licença GPL-3.0

- Licença alterada de Gene-In Limited Public Use License v1.0 para **GNU GPL v3.0 ou posterior**. As versões anteriores continuam com a licença em que foram distribuídas.
- README reescrito em inglês (`README.md`), com espelho em português (`README.pt-BR.md`): o que o programa faz, como funciona etapa por etapa, instalação, demonstração, banco, execução, saídas e limitações. O histórico de integrações saiu do README e fica neste arquivo.
- `CITATION.cff` com licença, data e resumo em inglês; `LEIA_PRIMEIRO.md` reduzido. Código, parâmetros, perfis e contrato Evidence não mudam.

## 2026-11-03 — fechamento de engenharia e identidade dos pacotes

- PR #10 incorporado à main: herança das opções do painel, recusa de configurações incompatíveis, conferência de IDs, cobertura restaurada e evidências de instalação/E2E de software. Resultados científicos não são reclassificados.
- Integração selecionada de melhorias de distribuição das candidatas: `git archive` preenche `SOURCE_COMMIT`; o empacotador inclui o mesmo commit em `RELEASE.json` e preserva a fonte original.
- Identificação rejeita marcadores não expandidos e tokens inválidos; metadados JSON não objetos conservam o fallback para a versão em `pyproject.toml`, sem exceção inesperada.
- Índice de repositórios e READMEs atualizados. Software 2.0.2 e contrato Evidence preservados; Builder continua separado.

## 2026-11-02 — painel, opções por execução e caminhos com espaços

- Comparação competitiva/decoy e remapeamento ficam disponíveis como opções independentes, inicialmente desligadas, na análise individual. O painel confere os arquivos e registra as escolhas; o [manual](docs/decoy-e-remapeamento.md) descreve campos e limites.
- Ferramentas do painel reunidas por função, inspeção pendente atualizada automaticamente e comparação distinguindo cobertura não medida de zero medido. Montagem individual preserva formato de entrada e relatório próprio.
- Preparo de índices aceita espaços também no nome do prefixo BLAST, conservando o nome interno dos componentes e um alias para o caminho escolhido. Cache compartilhado permite verificar cada indexador sem reconstrução desnecessária.
- Integração selecionada diretamente da main, sem Builder. Algoritmos, limiares, versão de software 2.0.2 e contrato Evidence permanecem preservados. Os novos testes reais verificam somente criação, inspeção e integridade de índices artificiais; não demonstram validação biológica integral.

## 2026-10-27 — correções de primeira execução (QA)

- O diagnóstico de ambiente não anuncia sucesso quando `blastdbcmd` falha, aborta ou o manifesto JSON é inválido/corrompido; encerra com mensagem PT/EN e código diferente de zero.
- Ctrl+C / SIGINT no wrapper e na CLI encerra a árvore de processos, imprime cancelamento e não trata a execução como concluída. O wrapper conserva o stdin do chamador no filho em background e espera o PID (até 120 s) escrever o recibo `cancelled` antes de um SIGKILL de último recurso.
- FASTQ gzip ou binário ilegível deixa de expor `utf-8 codec can't decode`; a mensagem pede reimportar o arquivo original.
- Documentação alinhada à main (PR #2 memória, PR #3 instalador). O ZIP não inclui banco BLAST nem FASTQ. `SOURCE_COMMIT` continua sendo gravado pelo empacotador para `genein --version` sem `.git`.

## 2026-10-22 — 2.0.2, integração de memória

- Integra o processamento em disco do resgate à distribuição 2.0.1, mantendo suas saídas, identidade, configuração e leitura de metadados de referência.
- Deduplica o BLAST do resgate em SQLite, sem fallback para carregar a tabela inteira em memória. Preserva o filtro em duas passagens e os hashes em fluxo já presentes na 2.0.1; melhora o tratamento de falhas, mantendo ledger/proveniência e o contrato da entrada: raw ausente encerra com erro; arquivo existente vazio produz somente cabeçalhos.
- Exporta a tabela completa e `candidate_summary.tsv` em fluxo; mantém um melhor hit por candidato, ordem/desempate, catálogo FASTA/BLAST, descrições, táxon e validação correspondente do resumo.
- Preserva byte a byte os quatro módulos de disco da b3: `aggregate_hsps.py`, `build_loci.py`, `build_hsp_evidence.py` e `competitive_hits.py`.
- Retira atribuições de configuração sem uso e documenta os globais consumidos pelos helpers, sem mudar a resolução da configuração.
- Mantém autoria/licença, VERSION/contrato Evidence `2.0.0-alpha.2`, parâmetros, perfis, locks e resultados históricos. Builder continua separado.
- A identificação 2.0.2 distingue o pacote da 2.0.1; não anuncia teto universal de RAM, solução geral de disco ou nova avaliação biológica. A integração de memória está na main (PR #2). Verificações e limites em [integração de memória](docs/memoria-e-disco.md).

## 2026-10-20 — 2.0.1, correção de distribuição

- A versão de software passa a 2.0.1. O arquivo `VERSION` e o contrato Evidence permanecem `2.0.0-alpha.2`. Parâmetros, perfis e locks científicos não mudam.
- O gerenciador de banco aceita um FASTA local com nome escolhido, e os padrões podem ir para `GENEIN_WORK_ROOT`.
- O relatório e o painel mostram `CANDIDATOS_PARA_REVISAO`. Os JSON conservam os códigos do contrato.
- Há `candidate_summary.tsv`, com um melhor hit por candidato, além da tabela completa.
- O pacote grava `SOURCE_COMMIT` para leitura sem a pasta `.git`.
- O micromamba do instalador fica em 2.9.0, com hash do tar.bz2.
- Registros internos de reteste ficam em `docs/desenvolvimento/` e fora do pacote.
- O texto de preparação de 20/10 fica em `descarte/` e não entra no pacote.
- Make, os scripts e o painel leem `picornavirus.env` e o banco BLAST na mesma ordem: `GENEIN_CONFIG_FILE`, o diretório de trabalho, `~/.gene-in` e a fonte. Na 2.0.0 essa leitura ficava só na fonte. Um perfil nomeado ignora `DB_QUERY`; só `custom` grava a consulta no manifesto.

## 2026-10-20 — 2.0.0, distribuição final de pesquisa

- Fecha a versão de software 2.0.0 para recuperação de sequências candidatas e triagem humana, preservando integralmente a rc1, seus pacotes, evidências e histórico Git.
- Atualiza os guias em português/inglês, apresentação, exemplos de instalação e citação para a versão 2.0.0. Originais documentais da rc1 preservados com SHA-256 antes das alterações.
- Mantém autoria, licença, contrato Evidence `2.0.0-alpha.2`, recuperação `fragment_recovery_20_100_v1`, revisão `scientific_review_20261005_v1`, parâmetros e conclusões científicas anteriores.
- Distingue as verificações aprovadas da rc1 dos recibos que identificarão os novos pacotes 2.0.0; não anuncia nova validação biológica ou reprodução independente.
- Registros e alcance neste histórico. A entrega é local, sem publicação remota de tag ou release nesta preparação.

## 2026-10-20 — 2.0.0rc1, candidata ao lançamento

- Consolida a base b3 para preparação de uma entrega de pesquisa e triagem humana; Gene-In Builder permanece desenvolvimento separado e fora do pacote desta candidata.
- Reorganiza README em português/inglês, entrada rápida, guias de instalação e uso, índice da documentação e acesso aos registros históricos.
- Documenta utilidades, entradas paired/single/contigs, MULTI, bancos e manifestos, controles, lotes, filtro de hospedeiro, servidor local e interpretação de arquivos/estados.
- Acrescenta `CITATION.cff` e guia de citação com autoria identificada na licença, sem inventar DOI, ORCID ou referência acadêmica.
- Corrige a ajuda do Makefile e a seleção explícita do ambiente nas trilhas de verificação; conserva os padrões científicos do processamento.
- Corrige o estado das trilhas para que falhas realmente executadas permaneçam `FAIL` também em `all-safe`; código 77 identifica teste não executado. Ajusta a leitura de versões BLAST e rejeita texto de ajuda como versão em cache/proveniência.
- Acrescenta preparação de ZIP/tar.gz a partir da fonte rastreada, com recusa de sobrescrita, manifesto de arquivos, hashes dos pacotes e conferência de membros; preserva o wrapper de empacotamento anterior.
- Organiza nomes internos de verificação e retira orientações e registros de desenvolvimento da distribuição; originais preservados separadamente. Parâmetros experimentais preservados, com identificadores de metadados atualizados.
- Preserva contrato Evidence `2.0.0-alpha.2`, recuperação `fragment_recovery_20_100_v1`, revisão `scientific_review_20261005_v1`, parâmetros científicos e resultados anteriores.
- Estado das verificações e do fechamento do pacote neste histórico. A preparação local não implica publicação remota ou nova validação biológica.

## 2026-10-09 — 2.0.0b3, reteste de engenharia

- BLAST curto em blocos com equivalência byte a byte; validação antecipada de controles e banco composto.
- Falhas de memória/sinais, limpeza de temporários, arquivos FASTQ simples, progresso de upload e revalidação de artefatos.
- Parâmetros científicos preservados. Relatório e limites da b3: `docs/desenvolvimento/` no repositório Git, fora do pacote distribuído.

## 2026-10-08 — 2.0.0b2, usabilidade

- Correções individuais de instalação, memória e interface registradas em `docs/desenvolvimento/` no repositório Git, fora do pacote distribuído.

## 2026-10-08 — 2.0.0b1, beta de pesquisa

- Guia de instalação, aplicações, primeira execução, limites, citação e retorno para pesquisadores convidados.
- Inventário das licenças do ambiente e avisos OFL das fontes locais; licença própria preservada.
- Diagnóstico respeita o ambiente explicitamente selecionado, sem usar silenciosamente outra instalação.
- Instalador rejeita plataformas incompatíveis antes de baixar ferramentas e prepara permissões dos scripts extraídos de ZIP.
- Apresentação editorial revisada e comando público `make test-tracks` para as trilhas de testes.
- Contratos e parâmetros científicos preservados. A beta identifica a distribuição; a validação científica adicional permanece pendente.
- Evidências e limites da verificação: `docs/desenvolvimento/` no repositório Git, fora do pacote distribuído.

## 2026-10-06 — entrega funcional organizada

- Integra a recuperação `fragment_recovery_20_100_v1` e as correções `scientific_review_20261005_v1`. O nome de repositório daquela etapa era `gene-in-estabilizado`; esta fonte está em `AlexgrothViro/GENE-IN-2.0.0`.
- Organiza documentação de instalação, bancos, arquitetura, desenvolvimento, resultados e limites científicos, com índice e README em português/inglês.
- Corrige a preparação da suíte para verificar a instalação da árvore atual e evitar downloads de build desnecessários.
- Acrescenta instalação explícita e testes de interface à integração contínua.
- Confere pré-requisitos da instalação nativa e trata falhas HTTP no download do micromamba.
- Retira identificação 1.1 dos lançadores de instalação atuais e documenta fontes dinâmicas para ShellCheck.
- Mantém o contrato Evidence `2.0.0-alpha.2`, parâmetros científicos, sequências históricas e resultados congelados.

## 2026-10-05 — correções científicas implementadas

Disponibilidade de candidatos separada de qualificação; união de bases alinhadas por referência/segmento; competição por query/referência/perfil; atribuição taxonômica com ambiguidade e alcance explícitos. O registro está em `docs/desenvolvimento/` no repositório Git, fora do pacote distribuído.

## 2026-10-02 a 2026-10-03 — recuperação integrada de 20–100 pb

Queries unificadas de contigs, fragmentos montados e reads; preservação de curtos na presença de longos; busca e proveniência; exportação de sequências; integração de MULTI/adaptadores na interface; verificações funcionais com ferramentas reais. O registro histórico está em `docs/desenvolvimento/` no repositório Git, fora do pacote distribuído.

O desenvolvimento anterior permanece no histórico Git e na branch de preservação da versão anterior. Resultados de campanhas anteriores não foram recalculados para esta publicação.
