
# Título do projeto:

# 📊 Análise Estatística de Churn em Plataforma de Streaming

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
![Statistics](https://img.shields.io/badge/Statistics-0A66C2?style=for-the-badge)
![Data Analysis](https://img.shields.io/badge/Data%20Analysis-4CAF50?style=for-the-badge)

Projeto desenvolvido com **Python** aplicando técnicas de **Estatística Descritiva** para investigar os fatores associados ao **Churn** de clientes de uma plataforma de streaming, utilizando **Pandas**, **Matplotlib** e boas práticas de organização e versionamento com **Git/GitHub**.

---

# 📊Análise Estatística de churn em Plataforma de Streaming

# Apresentação:

# 📊 Análise Estatística de Churn em Plataforma de Streaming

Projeto desenvolvido com Python para aplicar técnicas de Estatística Descritiva na análise do comportamento de clientes de uma plataforma de streaming.

Durante o projeto foram realizadas etapas de importação, limpeza e preparação dos dados, análises estatísticas univariadas e bivariadas, construção de visualizações gráficas e identificação dos principais fatores associados ao cancelamento (churn) dos clientes.

O projeto foi desenvolvido seguindo boas práticas de organização, versionamento com Git e GitHub e documentação técnica.

## 🎯 Problema de Negócio

Empresas de streaming dependem da retenção de clientes para manter sua receita e crescimento. O cancelamento de assinaturas (churn) representa uma perda financeira significativa e pode indicar problemas relacionados à experiência do usuário ou ao valor percebido pelo serviço.

Diante desse cenário, surge a necessidade de compreender quais características estão mais associadas ao cancelamento dos clientes, permitindo identificar padrões de comportamento e gerar informações que apoiem decisões estratégicas voltadas à retenção de usuários.

Neste projeto, foi realizada uma análise estatística de uma base de dados de clientes de uma plataforma de streaming com o objetivo de investigar a relação entre diferentes variáveis e o churn, fornecendo insights baseados em dados para apoiar futuras ações da empresa.


## 🎯 Objetivos

### Objetivo Geral

Aplicar técnicas de Estatística Descritiva para analisar o comportamento dos clientes de uma plataforma de streaming, identificando padrões e fatores associados ao cancelamento das assinaturas (churn), de forma a transformar dados em informações úteis para a tomada de decisão.

### Objetivos Específicos

* Importar e preparar a base de dados para análise;
* Realizar o tratamento e a limpeza dos dados;
* Construir análises estatísticas univariadas das principais variáveis;
* Desenvolver análises bivariadas relacionando diferentes variáveis ao churn;
* Criar tabelas de frequências, distribuições e percentuais;
* Construir gráficos estatísticos para facilitar a interpretação dos dados;
* Identificar padrões e gerar insights sobre os fatores mais associados ao cancelamento dos clientes;
* Aplicar boas práticas de organização do projeto, versionamento com Git e GitHub e documentação técnica.


## 📂 Dataset

O projeto utiliza uma base de dados contendo informações de clientes de uma plataforma de streaming, desenvolvida para estudos de análise estatística e análise de dados.

Cada registro representa um cliente da plataforma e reúne informações relacionadas ao seu perfil, comportamento de consumo e situação da assinatura.Dataset real do kaggle.

### Principais variáveis analisadas

* **Age** – Idade do cliente;
* **Gender** – Gênero;
* **Subscription_Type** – Tipo de assinatura;
* **Monthly_Charges** – Valor mensal da assinatura;
* **Watch_Time_Hours** – Tempo de consumo da plataforma;
* **Content_Watched** – Quantidade de conteúdos assistidos;
* **Favorite_Genre** – Gênero de conteúdo preferido;
* **Satisfaction_Score** – Nível de satisfação do cliente;
* **Region** – Região onde o cliente está localizado;
* **Payment_Method** – Método de pagamento utilizado;
* **Account_Age_Months** – Tempo de assinatura da plataforma;
* **Churned** – Situação do cliente (permaneceu ou cancelou a assinatura).

Essas informações serviram como base para a construção das análises estatísticas descritivas e bivariadas desenvolvidas ao longo do projeto.


## 🛠️ Tecnologias Utilizadas

As seguintes tecnologias e ferramentas foram utilizadas durante o desenvolvimento deste projeto:

| Tecnologia                       | Finalidade                                                                         |
| -------------------------------- | ---------------------------------------------------------------------------------- |
| **Python**                       | Linguagem principal utilizada para manipulação, análise e visualização dos dados.  |
| **Pandas**                       | Importação, tratamento, limpeza e análise estatística dos dados.                   |
| **Matplotlib**                   | Construção dos gráficos estatísticos utilizados na análise descritiva e bivariada. |
| **Git**                          | Controle de versão durante todo o desenvolvimento do projeto.                      |
| **GitHub**                       | Hospedagem do repositório, gerenciamento das branches e versionamento remoto.      |
| **Visual Studio Code (VS Code)** | Ambiente de desenvolvimento utilizado para implementação do projeto.               |
| **CSV**                          | Formato utilizado para armazenamento da base de dados analisada.                   |


## 📁 Estrutura do Projeto

```text
estatistica-consumo-streaming/
│
├── data/
│   ├── raw/
│   │   └── streaming_dataset.csv
│   └── processed/
│
├── graficos/
│   ├── grafico_churn_satisfacao.png
│   ├── grafico_churn_gasto.png
│   ├── grafico_churn_assinatura.png
│   ├── grafico_churn_regiao.png
│   └── grafico_churn_pagamento.png
│
├── images/
│
├── src/
│   └── importacao_dataset.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

### Organização das pastas

* **data/** → Armazena a base de dados utilizada no projeto.
* **graficos/** → Contém todos os gráficos gerados automaticamente pelo código durante as análises estatísticas.
* **images/** → Reúne as imagens utilizadas na documentação do projeto (README).
* **src/** → Contém todo o código-fonte responsável pela importação, tratamento, análise estatística e geração dos gráficos.
* **README.md** → Documentação principal do projeto.
* **requirements.txt** → Lista das dependências necessárias para executar o projeto.
* **.gitignore** → Arquivos e diretórios ignorados pelo Git.

## 🔬 Metodologia

O desenvolvimento do projeto foi dividido em etapas, seguindo um fluxo estruturado de análise de dados para garantir a organização do processo e a confiabilidade dos resultados obtidos.

### 1. Importação dos Dados

* Carregamento da base de dados em formato CSV utilizando a biblioteca Pandas.Veio do kaggle a base de dados.

### 2. Limpeza e Preparação dos Dados

* Verificação da estrutura da base;
* Identificação e tratamento de inconsistências;
* Organização das variáveis para análise;
* Criação de variáveis categóricas (faixas) para facilitar a interpretação estatística.

### 3. Análise Estatística Descritiva

Foram realizadas análises univariadas das principais variáveis da base, utilizando:

* tabelas de frequências;
* medidas descritivas;
* distribuições dos dados;
* gráficos estatísticos.

### 4. Análise Bivariada

Foi investigada a relação entre o cancelamento dos clientes (Churn) e diferentes características da base de dados por meio de:

* tabelas cruzadas (`pd.crosstab()`);
* frequências absolutas;
* frequências relativas (percentuais);
* gráficos comparativos;
* interpretação estatística dos resultados.

As seguintes relações foram analisadas:

* Satisfação × Churn;
* Faixa de Gasto × Churn;
* Faixa de Assinatura × Churn;
* Região × Churn;
* Método de Pagamento × Churn.

### 5. Geração de Insights

Ao final das análises, os resultados foram interpretados para identificar os fatores com maior associação ao cancelamento dos clientes, produzindo informações que podem apoiar futuras decisões de negócio voltadas à retenção de usuários.


## 📈 Principais Análises Realizadas

Durante o desenvolvimento do projeto foram realizadas análises estatísticas com o objetivo de compreender o comportamento dos clientes e identificar fatores associados ao cancelamento das assinaturas (churn).

## 📊 Principais Gráficos

Durante a análise estatística foram produzidas diversas visualizações para facilitar a interpretação dos dados e identificar padrões relacionados ao churn dos clientes.

<table>
<tr>

<td align="center" width="50%">

### 📌 Churn × Satisfação

<img src="images/grafico_churn_satisfacao.png" width="100%">

A satisfação foi a variável com maior associação ao cancelamento dos clientes.

</td>

<td align="center" width="50%">

### 📌 Churn × Faixa de Gasto

<img src="images/grafico_churn_gasto.png" width="100%">

Clientes pertencentes a diferentes faixas de gasto apresentaram comportamentos distintos em relação ao churn.

</td>

</tr>

<tr>

<td align="center">

### 📌 Churn × Região

<img src="images/grafico_churn_regiao.png" width="100%">

As regiões apresentaram percentuais bastante semelhantes de cancelamento.

</td>

<td align="center">

### 📌 Churn × Método de Pagamento

<img src="images/grafico_churn_pagamento.png" width="100%">

O método de pagamento demonstrou pouca influência sobre o churn.

</td>

</tr>

</table>

### 📌 Resumo

Entre todas as análises realizadas, a satisfação do cliente destacou-se como o fator mais fortemente associado ao churn. Em contrapartida, região e método de pagamento apresentaram baixa capacidade de explicar o cancelamento das assinaturas.

### 📊 Análises Univariadas

Foram desenvolvidas análises individuais das principais variáveis da base de dados, permitindo compreender sua distribuição e características.

As análises incluíram:

* Distribuição da idade dos clientes;
* Distribuição por gênero;
* Distribuição dos tipos de assinatura;
* Distribuição do tempo de assinatura;
* Distribuição do método de pagamento;
* Distribuição das regiões;
* Distribuição dos níveis de satisfação;
* Distribuição dos valores mensais pagos.

Para cada variável foram construídas tabelas estatísticas e gráficos descritivos.

---

### 📊 Análises Bivariadas

Após compreender o comportamento individual das variáveis, foram realizadas análises relacionando cada uma delas com o cancelamento das assinaturas (Churn).

Foram construídas:

* Tabelas cruzadas (frequências absolutas);
* Tabelas percentuais (frequências relativas);
* Gráficos comparativos;
* Interpretação estatística dos resultados.

As relações analisadas foram:

* Satisfação × Churn;
* Faixa de Gasto × Churn;
* Faixa de Assinatura × Churn;
* Região × Churn;
* Método de Pagamento × Churn.

Essas análises permitiram identificar quais características apresentaram maior associação com o cancelamento dos clientes e quais demonstraram pouca influência sobre o churn.





## 💡 Principais Insights

A análise estatística permitiu identificar padrões importantes relacionados ao comportamento dos clientes e ao cancelamento das assinaturas.

Os principais insights obtidos foram:

* **A satisfação do cliente foi o fator que apresentou maior associação com o churn**, indicando que clientes menos satisfeitos possuem maior propensão ao cancelamento.

* **A faixa de gasto mensal também demonstrou influência sobre o churn**, sugerindo que o valor pago pode estar relacionado à percepção de custo-benefício do serviço.

* **O tempo de assinatura apresentou diferenças pouco expressivas entre os grupos**, indicando que clientes antigos e recentes possuem comportamentos semelhantes em relação ao cancelamento.

* **A região geográfica apresentou baixo impacto sobre o churn**, não sendo observadas diferenças relevantes entre as localidades analisadas.

* **O método de pagamento também apresentou pouca influência**, uma vez que os percentuais de cancelamento permaneceram bastante semelhantes entre as diferentes formas de pagamento.

### Conclusão Geral

Entre todas as variáveis analisadas, a satisfação do cliente foi o fator mais fortemente associado ao cancelamento das assinaturas, destacando-se como a principal oportunidade para estratégias de retenção de clientes. Em contrapartida, variáveis como região, tempo de assinatura e método de pagamento apresentaram baixa capacidade de explicar o churn observado na base de dados.


## 📚 Aprendizados

O desenvolvimento deste projeto proporcionou a aplicação prática de conceitos fundamentais de Estatística, Análise de Dados e desenvolvimento de software, permitindo consolidar conhecimentos técnicos e fortalecer o raciocínio analítico.

Durante o projeto foram desenvolvidas as seguintes competências:

### Estatística

* Aplicação de Estatística Descritiva;
* Construção de tabelas de frequências e distribuições;
* Cálculo e interpretação de frequências relativas (percentuais);
* Desenvolvimento de análises univariadas e bivariadas;
* Interpretação estatística orientada à tomada de decisão.

### Análise de Dados

* Importação e preparação de bases de dados;
* Limpeza e organização dos dados;
* Transformação de variáveis para facilitar análises estatísticas;
* Identificação de padrões e geração de insights.

### Python

* Manipulação de dados utilizando Pandas;
* Construção de tabelas cruzadas com `pd.crosstab()`;
* Desenvolvimento de visualizações estatísticas com Matplotlib;
* Organização e estruturação do código em um projeto de análise de dados.

### Versionamento

* Utilização de Git e GitHub seguindo fluxo baseado em branches;
* Criação de commits semânticos;
* Gerenciamento de Pull Requests e Merge Requests;
* Organização do desenvolvimento de funcionalidades de forma incremental.

### Competências Desenvolvidas

Além dos conhecimentos técnicos, este projeto fortaleceu habilidades importantes para atuação na área de Dados, como organização de projetos, interpretação crítica de resultados, comunicação de insights e utilização de dados para apoiar decisões de negócio.


## 🚀 Como Executar o Projeto

### 1. Clone este repositório

```bash
git clone https://github.com/AgathaAlmeida7/estatistica-consumo-streaming.git
```

### 2. Acesse a pasta do projeto

```bash
cd estatistica-consumo-streaming
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute o projeto

```bash
python src/importacao_dataset.py
```

Após a execução, o projeto realizará todas as etapas da análise estatística, exibirá os resultados no terminal e gerará automaticamente os gráficos utilizados durante o estudo na pasta `graficos/`.

## 👩‍💻 Autora

**Agatha Joana Almeida Silva**

Estudante e desenvolvedora em formação na área de Dados, com foco em Estatística, Análise de Dados, Banco de Dados e Ciência de Dados.

Este projeto faz parte da minha jornada de formação prática, buscando aplicar conceitos estatísticos e técnicas de análise de dados na resolução de problemas de negócio, utilizando boas práticas de programação, documentação e versionamento de código.

### 📫 Contato

* **GitHub:** https://github.com/AgathaAlmeida7
* **LinkedIn:** *(https://www.linkedin.com/in/agathaalmeiida7/)*
