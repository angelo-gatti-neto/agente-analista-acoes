# Agente Analista de Ações

## 📖 Sobre o Projeto

O **Agente Analista de Ações** é uma ferramenta de linha de comando desenvolvida em Python para automatizar a análise de ações da bolsa de valores brasileira (B3). O agente coleta dados fundamentalistas, técnicos e notícias recentes para gerar um relatório consolidado com um parecer sobre a ação analisada.

Ao final de cada análise, um relatório detalhado é salvo em formato PDF.

---

## ✨ Funcionalidades

-   **Análise Fundamentalista:** Coleta de indicadores chave como P/L, P/VP, Dividend Yield e ROE.
-   **Análise Técnica:** Cálculo de Médias Móveis Exponenciais (MME), Índice de Força Relativa (IFR) e Bandas de Bollinger.
-   **Análise de Notícias:** Busca por notícias recentes relacionadas à empresa e realiza uma análise de sentimento para medir o humor do mercado.
-   **Relatório Consolidado:** Apresenta todas as informações de forma clara no terminal.
-   **Exportação para PDF:** Salva cada relatório gerado em um arquivo PDF para registro e consulta posterior.

---

## 🛠️ Estrutura do Projeto

O projeto é modularizado para facilitar a manutenção e escalabilidade: 

/agente_analista_acoes/
|-- main.py                 # Orquestrador principal do agente
|-- data_collector.py       # Módulo para coletar dados (yfinance)
|-- technical_analyzer.py   # Módulo para análise técnica (TA-Lib)
|-- news_analyzer.py        # Módulo para análise de notícias (NewsAPI)
|-- report_generator.py     # Módulo para gerar o relatório em texto e PDF
|-- config.py.example       # Arquivo de exemplo para configuração
|-- requirements.txt        # Lista de dependências do projeto
|-- .gitignore              # Arquivo para ignorar segredos e arquivos desnecessários
|-- README.md               # Este arquivo

---

## 🚀 Como Executar

### Pré-requisitos

-   Python 3.8 ou superior
-   Acesso à linha de comando (Terminal, PowerShell, etc.)

### 1. Clone o Repositório

```bash
git clone https://github.com/angelo-gatti-neto/agente-analista-acoes
cd agente_analista_acoes

Claro, sem problemas. Aqui está o conteúdo completo para o arquivo README.md em um único bloco de código para facilitar a cópia.

Basta copiar todo o texto abaixo e colar diretamente no seu arquivo README.md.

Markdown

# Agente Analista de Ações

## 📖 Sobre o Projeto

O **Agente Analista de Ações** é uma ferramenta de linha de comando desenvolvida em Python para automatizar a análise de ações da bolsa de valores brasileira (B3). O agente coleta dados fundamentalistas, técnicos e notícias recentes para gerar um relatório consolidado com um parecer sobre a ação analisada.

Ao final de cada análise, um relatório detalhado é salvo em formato PDF.

---

## ✨ Funcionalidades

-   **Análise Fundamentalista:** Coleta de indicadores chave como P/L, P/VP, Dividend Yield e ROE.
-   **Análise Técnica:** Cálculo de Médias Móveis Exponenciais (MME), Índice de Força Relativa (IFR) e Bandas de Bollinger.
-   **Análise de Notícias:** Busca por notícias recentes relacionadas à empresa e realiza uma análise de sentimento para medir o humor do mercado.
-   **Relatório Consolidado:** Apresenta todas as informações de forma clara no terminal.
-   **Exportação para PDF:** Salva cada relatório gerado em um arquivo PDF para registro e consulta posterior.

---

## 🛠️ Estrutura do Projeto

O projeto é modularizado para facilitar a manutenção e escalabilidade:

/agente_analista_acoes/
|-- main.py                 # Orquestrador principal do agente
|-- data_collector.py       # Módulo para coletar dados (yfinance)
|-- technical_analyzer.py   # Módulo para análise técnica (TA-Lib)
|-- news_analyzer.py        # Módulo para análise de notícias (NewsAPI)
|-- report_generator.py     # Módulo para gerar o relatório em texto e PDF
|-- config.py.example       # Arquivo de exemplo para configuração
|-- requirements.txt        # Lista de dependências do projeto
|-- .gitignore              # Arquivo para ignorar segredos e arquivos desnecessários
|-- README.md               # Este arquivo


---

## 🚀 Como Executar

### Pré-requisitos

-   Python 3.8 ou superior
-   Acesso à linha de comando (Terminal, PowerShell, etc.)

### 1. Clone o Repositório

```bash
git clone [https://url-do-seu-repositorio-aqui.git](https://url-do-seu-repositorio-aqui.git)
cd agente_analista_acoes

## 2. Configure a Chave de API
Você precisará de uma chave de API do NewsAPI.org para a análise de notícias.

Renomeie o arquivo config.py.example para config.py.

Abra o arquivo config.py e substitua 'SUA_CHAVE_API_VEM_AQUI' pela sua chave de API.

## 3. Instale as Dependências
É altamente recomendável criar um ambiente virtual:

# Criar ambiente virtual
python -m venv venv

# Ativar (Windows)
.\venv\Scripts\activate

# Ativar (Linux/Mac)
# source venv/bin/activate

Com o ambiente ativado, instale as bibliotecas necessárias:

pip install -r requirements.txt

Observação para usuários Windows: A biblioteca TA-Lib pode exigir uma instalação especial. Se a instalação acima falhar, siga as instruções em TA-Lib Installation Guide para baixar o arquivo .whl correspondente à sua versão do Python e instale-o com pip install nome_do_arquivo.whl.

## 4. Execute o Agente
Finalmente, para iniciar o programa, execute:

python main.py

O agente solicitará que você digite o ticker de uma ação (ex: PETR4.SA, VALE3.SA) para iniciar a análise.

---

# 📄 Aviso Legal

Este projeto é uma ferramenta para fins educacionais e de estudo. As análises e recomendações geradas são automatizadas e não constituem conselho de investimento. Sempre realize sua própria pesquisa e/ou consulte um profissional financeiro antes de tomar qualquer decisão de investimento.