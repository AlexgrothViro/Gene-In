# Começar — Gene-In Motor 2.1.0

**Candidata · ainda não publicada.** O pacote oficial ainda está indisponível. Para avaliar esta versão, obtenha do responsável uma cópia autorizada da fonte e o SHA completo esperado (o código de 40 caracteres que identifica o commit). Sem ambos, aguarde a entrega.

Este guia é para o terminal do Linux ou do Ubuntu no WSL2. No Windows, sem usar o terminal, prefira o aplicativo Gene-In Desktop, que instala e abre este mesmo motor.

[Voltar ao README](../README.md) · [Instalação e reprodução](installation-reproducibility.md) · [Estado da validação](validacao.md)

## 1. Conferir a fonte e os requisitos

Abra um terminal na raiz da cópia fornecida (a pasta que contém `README.md` e `bundle/`). Em um checkout Git, execute `git rev-parse HEAD` e compare a saída com o SHA completo informado para a avaliação. Em um pacote recebido para conferência, leia a primeira linha de `SOURCE_COMMIT` e confirme também o hash do pacote conforme a entrega. Prossiga somente com a revisão esperada.

- **Sistema.** Linux `x86_64` ou Ubuntu 24.04 no WSL2.
- **Ferramentas.** Bash, `make`, Python 3, `curl`, `tar`, `bzip2` e internet na primeira instalação.
- **Recursos.** Cerca de **6 GB livres em disco** para o ambiente, **2 GiB de memória livre** para a montagem e cerca de **45 GB livres em disco** para bancos e amostras maiores.

## 2. Instalar a partir da fonte conferida

Na raiz da cópia:

```bash
bash bundle/install_wsl.sh
```

O instalador atende Linux nativo e Ubuntu no WSL2. Mantenha a pasta-fonte no mesmo local. Se for usar um ambiente isolado, consulte [Instalação e reprodução](installation-reproducibility.md#linux-ou-terminal-ubuntuwsl) antes de instalar.

## 3. Fazer a primeira verificação

```bash
bash bundle/run.sh test-env
bash bundle/run.sh genein --version
bash bundle/run.sh genein run --help
```

O primeiro comando confere as ferramentas do ambiente; o segundo mostra a versão e o commit; o terceiro lista as opções de uma análise. A versão esperada é `2.1.0`. `SOURCE_COMMIT` identifica a revisão da fonte. `VERSION` (`2.0.0-alpha.2`) identifica o esquema Evidence.

Para verificar a abertura do painel, execute `bash run_linux.sh` e use o endereço local completo exibido no terminal. Confira se o painel abre e encerre com `Ctrl+C`, sem baixar bancos nem iniciar análises.

## 4. Próximo passo: banco e primeira análise

O pacote não traz bancos de referência. Antes da primeira análise, prepare um banco (no painel, em **Nova análise**, etapa **Banco**, botão **Preparar banco selecionado**; ou pela linha de comando) e depois escolha a amostra. Os comandos e exemplos estão em [Uso e bancos](uso-e-bancos.md). Os resultados são candidatos para revisão humana, não diagnóstico.

## 5. Se algo falhar

- **A instalação para por falta de ferramentas.** Consulte os pré-requisitos em [Instalação e reprodução](installation-reproducibility.md) e repita a instalação.
- **A pasta-fonte foi movida.** Restaure o caminho original ou reinstale a partir da nova localização.
- **O painel recusa o acesso.** Use o endereço completo com o identificador de sessão exibido no terminal atual. Veja [Portas do painel](dashboard-portas.md).
- **Versões aceitas do Builder.** O `--builder-dir` do Motor `2.1.0` aceita `1.0.0`, `1.0.1`, `1.0.2`, `1.1.0` e a candidata `1.1.1`. Aponte para a pasta de saída completa do Builder: sem `resumo.json`, a importação para com uma mensagem.
