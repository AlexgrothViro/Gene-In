# Começar — Gene-In Motor 2.1.0

**Publicado** como `v2.1.0` em 14/12/2026 (tag `v2.1.0`, commit `7b409524df960bfb36c13f9ffcc0f42b8b94304b`). Baixe a fonte pela release `v2.1.0` do repositório `AlexgrothViro/Gene-In` no GitHub (arquivo *Source code*) ou clone a tag: `git clone --branch v2.1.0` seguido do endereço do repositório.

Este guia é para o terminal do Linux ou do Ubuntu no WSL2. No Windows, sem usar o terminal, prefira o aplicativo Gene-In Desktop, que instala e abre este mesmo motor.

[Voltar ao README](../README.md) · [Instalação e reprodução](installation-reproducibility.md) · [Estado da validação](validacao.md)

## 1. Conferir a fonte e os requisitos

Abra um terminal na raiz da fonte (a pasta que contém `README.md` e `bundle/`). Quem clonou a tag `v2.1.0` vê `git rev-parse HEAD` igual a `7b409524df960bfb36c13f9ffcc0f42b8b94304b`; quem clonou a `main` vê o commit mais recente, que é normal. No arquivo *Source code* da release, a primeira linha de `SOURCE_COMMIT` traz o commit da tag. `bash bundle/run.sh genein --version` mostra a versão e o commit; ele diz `commit unavailable` quando a pasta foi copiada sem o `.git` e sem ser pelo arquivo da release, e nesse caso a cópia não é rastreável.

- **Sistema.** Linux `x86_64` ou Ubuntu 24.04 no WSL2.
- **Ferramentas.** Bash, `make`, Python 3, `curl`, `tar`, `bzip2` e internet na primeira instalação.
- **Recursos.** Cerca de **6 GB livres em disco** para o ambiente, **2 GiB de memória livre** para a montagem e cerca de **45 GB livres em disco** para bancos e amostras maiores.

## 2. Instalar a partir da fonte conferida

Na raiz da cópia:

```bash
bash bundle/install_wsl.sh
```

O instalador atende Linux nativo e Ubuntu no WSL2. Mantenha a pasta-fonte no mesmo local. Se for usar um ambiente isolado, consulte [Instalação e reprodução](installation-reproducibility.md#linux-ou-terminal-ubuntuwsl) antes de instalar.

O instalador baixa o micromamba do endereço oficial e, se ele estiver indisponível ou bloqueado na sua rede, do espelho oficial no GitHub; o arquivo só é aceito se o SHA-256 conferir. Numa máquina sem internet, baixe o mesmo arquivo em outro computador e salve como `bundle/cache/micromamba.tar.bz2` dentro desta cópia antes de instalar. Os pacotes científicos, porém, ainda exigem internet na primeira instalação.

## 3. Fazer a primeira verificação

```bash
bash bundle/run.sh test-env
bash bundle/run.sh genein --version
bash bundle/run.sh genein run --help
```

O primeiro comando confere as ferramentas do ambiente; o segundo mostra a versão e o commit; o terceiro lista as opções de uma análise. A versão esperada é `2.1.0`. `SOURCE_COMMIT` identifica a revisão da fonte. `VERSION` (`2.0.0-alpha.2`) identifica o esquema Evidence.

Para verificar a abertura do painel, execute `bash run_linux.sh` e use o endereço local completo exibido no terminal. Confira se o painel abre e encerre com `Ctrl+C`, sem baixar bancos nem iniciar análises.

## 4. Primeiro teste completo, em poucos minutos, sem internet

Antes de usar amostra de verdade, vale rodar o caminho inteiro com um exemplo gerado na hora. Ele é **sintético**: não representa vírus nenhum e não demonstra detecção, só mostra que a instalação funciona de ponta a ponta.

Na raiz da fonte:

```bash
# 1. Gera um par de FASTQ e a referência correspondente numa pasta fora do programa
python3 scripts/ops/make_demo_fastq.py --random --save-ref ~/genein-exemplo/referencia_exemplo.fasta \
  --outdir ~/genein-exemplo --sample EXEMPLO --pairs 600 --seed 7

# 2. Monta um banco local a partir dessa referência (sem NCBI)
make db DB=exemplo_local REF_FASTA=~/genein-exemplo/referencia_exemplo.fasta

# 3. Roda a análise
bundle/run.sh genein run --sample EXEMPLO \
  --r1 ~/genein-exemplo/EXEMPLO_R1.fastq.gz --r2 ~/genein-exemplo/EXEMPLO_R2.fastq.gz \
  --output-root ~/genein-exemplo/run --blast-db blastdb/exemplo_local \
  --assembler spades --threads 2
```

O relatório sai em `~/genein-exemplo/run/results/reports/EXEMPLO_summary.md`. Com essa semente, o esperado é **1 contig de cerca de 10 kb com identidade 100%** contra a referência `exemplo_sintetico_10kb`. A execução leva poucos segundos e usa pouca memória. Sem `--save-ref`, o mesmo comando gera um **controle negativo** (leituras de sequência aleatória, que não devem bater com banco nenhum).

Se você usa o ambiente do `bundle/`, prefixe os comandos com `bash bundle/run.sh`. Para apagar o banco e os resultados do teste, use `make clean-safe` e remova a pasta `~/genein-exemplo`.

## 5. Banco de referência e primeira análise de verdade

O pacote não traz bancos de referência. Antes da primeira análise, prepare um banco (no painel, em **Nova análise**, etapa **Banco**, botão **Preparar banco selecionado**; ou pela linha de comando) e depois escolha a amostra. Os comandos e exemplos estão em [Uso e bancos](uso-e-bancos.md). Os resultados são candidatos para revisão humana, não diagnóstico.

## 6. Se algo falhar

- **A instalação para por falta de ferramentas.** Consulte os pré-requisitos em [Instalação e reprodução](installation-reproducibility.md) e repita a instalação.
- **A pasta-fonte foi movida.** Restaure o caminho original ou reinstale a partir da nova localização.
- **O painel recusa o acesso.** Use o endereço completo com o identificador de sessão exibido no terminal atual. Veja [Portas do painel](dashboard-portas.md).
- **Versões aceitas do Builder.** O `--builder-dir` do Motor `2.1.0` aceita `1.0.0`, `1.0.1`, `1.0.2`, `1.1.0` e `1.1.1`. Aponte para a pasta de saída completa do Builder: sem `resumo.json`, a importação para com uma mensagem.
