# Começar — Gene-In Motor (`2.1.0`)

> **Status:** **Candidata · ainda não publicada.**  
> Ainda não há tag oficial, pacote ZIP de release publicado, DOI emitido nem data de publicação confirmada. Enquanto estiver em revisão, trabalhe apenas sobre um commit fixo verificado pelo autor (nunca sobre uma branch mutável).

Este é um guia independente para usar o **Gene-In Motor** por linha de comando ou pelo painel web local em **Linux `x86_64`** (ou **Windows x64 com Ubuntu no WSL2**), sem depender de nenhum instalador desktop separado.

---

## 1. Versão do programa vs. versão do esquema de resultados

| Identificador | Valor na candidata atual | O que identifica |
|---|---|---|
| **Versão do software** | `2.1.0` | Código do pipeline e regras científicas (`scientific_review_20261202_v1`, perfil `open-analysis` `3.1`), impressa por `genein --version` e gravada em `RELEASE.json` e `SOURCE_COMMIT` |
| **Esquema de resultados (`VERSION`)** | `2.0.0-alpha.2` | Contrato estrutural dos arquivos Evidence emitidos (`pipeline_version`), congelado para manter leitura de relatórios anteriores |

**Separação entre testes de software e evidência científica:** as suítes automatizadas de engenharia, contratos JSON, painel local e regressões controladas em sequências sintéticas foram verificadas no código; a validação de sensibilidade e especificidade em amostras biológicas reais permanece **não medida**.

---

## 2. Requisitos e instalação (caminho único)

Pré-requisitos no Linux `x86_64` ou terminal Ubuntu no WSL2: `bash`, `make`, `python3`, `curl`, `tar`, `bzip2`, `git`, internet na primeira instalação, cerca de **6 GB livres** para o ambiente em `~/.gene-in-bundle` e ao menos **2 GiB de RAM livre** para montagem (`~45 GB` livres sugeridos em disco para bancos e amostras maiores).

Mantenha a pasta do repositório fixa no mesmo local após instalar (os wrappers chamam scripts desta mesma árvore):

```bash
git clone https://github.com/AlexgrothViro/Gene-In.git
cd Gene-In
git checkout --detach <COMMIT_SHA>
bash bundle/install_wsl.sh
```

> O nome `bundle/install_wsl.sh` é histórico e funciona igualmente em Linux nativo `x86_64` e em Ubuntu sob WSL2. Para instalar em um prefixo isolado sem sobrescrever outro ambiente, defina `export GENEIN_BUNDLE_DIR="$HOME/.gene-in-2.1.0"` antes do comando e antes de cada execução.

Mais detalhes sobre variáveis de ambiente, locks conda (`environment.lock.yml`) e uso em lote estão em [Instalação e reprodução](installation-reproducibility.md) e [Uso e bancos](uso-e-bancos.md).

---

## 3. Primeira verificação segura (sem análise biológica)

Após concluir `bash bundle/install_wsl.sh`, execute apenas verificações estruturais de ambiente e interface (sem baixar bancos reais do NCBI e sem rodar amostras):

1. Confira ferramentas, espaço livre e memória do ambiente instalado:

```bash
bash bundle/run.sh test-env
```

2. Confira a identidade instalada e as opções disponíveis sem disparar processamento:

```bash
bash bundle/run.sh genein --version
bash bundle/run.sh genein run --help
```

3. *(Opcional — painel local com motor analítico parado)* Inicie o servidor web em loopback (`127.0.0.1`), abra no navegador a URL completa impressa no terminal (contendo o token de sessão `?t=...`), confirme que as abas **Nova análise**, **Resultados** e **Histórico** abrem sem erro e encerre imediatamente no terminal com `Ctrl+C`:

```bash
bash run_linux.sh
```

Para executar análises depois de validar a instalação, prepare primeiro um banco com manifesto `.db-manifest.json` seguindo [Uso e bancos](uso-e-bancos.md). Note que o parâmetro `--builder-dir` do Motor `2.1.0` aceita apenas pastas geradas pelo Gene-In Builder `1.0.0`, `1.0.1` ou `1.0.2` (saídas `1.1.0` são recusadas).

---

## 4. Solução dos problemas mais comuns

| Sintoma | Causa comum e como resolver |
|---|---|
| **Falta `make`, `curl` ou `bzip2` no Linux** | Em Debian/Ubuntu, instale os pré-requisitos básicos e repita `bash bundle/install_wsl.sh` (o instalador interrompe com erro curto se não puder instalar). |
| **Pasta-fonte movida após instalar** | Os adaptadores de pipeline residem na própria árvore-fonte; devolva a pasta ao caminho original ou rode novamente `bash bundle/install_wsl.sh` a partir da nova localização. |
| **Montagem recusada por memória insuficiente (`< 2 GiB`)** | No Windows com WSL2, defina `memory=` no arquivo `%UserProfile%\.wslconfig`, reinicie o WSL e confira novamente com `bash bundle/run.sh test-env`. |
| **Erro `No module named genein` ou cópia errada executada** | Prefira sempre chamar via `bash bundle/run.sh genein ...`, que vincula o wrapper ao checkout atual sem depender de ativação manual de ambiente. |
| **Banco BLAST recusado no `genein run`** | O banco precisa ter o arquivo `<PREFIXO>.db-manifest.json` gerado pelo fluxo de preparo em [Uso e bancos](uso-e-bancos.md). |
| **Erro de pasta de saída já existente ou dentro da fonte** | Passe em `--output-root` um diretório novo que ainda não exista e fique fora da pasta do código-fonte. |
| **Painel web recusa acesso em `http://127.0.0.1:8000`** | Copie do terminal o endereço **completo** com o token de sessão `?t=...`, que muda a cada execução para impedir acesso de outras abas/sites. |
| **Erro de SQLite / disco cheio durante análise** | Confira espaço e permissão tanto em `--output-root` quanto em `TMPDIR` (se definido); nunca reutilize a pasta parcial ao repetir. |
