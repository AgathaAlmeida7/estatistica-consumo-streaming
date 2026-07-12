import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv(
    "data/raw/streaming.csv"
)

print(df.head().to_string(index=False))

print("\n Quantidade de linhas e colunas:")
print(df.shape)
print("\n Nomes das colunas:")
print(df.columns)
print("\n Informações do dataset:")
print(df.info())

# =====================================
# CLASSIFICACAO ESTATISTICA DAS VARIAVEIS
# =====================================

dicionario_variaveis={
    "customer_id":{
        "descricao":"identificador unico do cliente",
        "tipo_estatistico":"qualitativa nominal"
    },
    "age":{
        "descricao":"idade do cliente",
        "tipo_estatistico":"quantitativa continua"
    },
    "gender":{
        "descricao":"genero do cliente",
        "tipo_estatistico":"qualitativa nominal"
    },
    "region":{
        "descricao":"regiao do cliente",
        "tipo_estatistico":"qualitativa nominal"
    },
    "payment_method":{
        "descricao":"metodo de pagamento utilizado",
        "tipo_estatistico":"qualitativa nominal"
    },
    "subscription_length":{
        "descricao":"tempo de assinatura em meses",
        "tipo_estatistico":"quantitativa discreta"
    },
    "support_tickets_raised":{
        "descricao":"quantidade de chamados abertos",
        "tipo_estatistico":"quantitativa discreta"
    },
    "satisfaction_score":{
        "descricao":"nivel de satisfacao do cliente",
        "tipo_estatistico":"quantidade discreta"
    },
    "discount_offered":{
        "descricao":"percentual de desconto oferecido",
        "tipo_estatistico":"quantitativa continua"
    },
    "last_activity":{
        "descricao":"dias desde a ultima atividade",
        "tipo_estatistico":"quantitativa discreta"
    },
    "monthly_spend":{
        "descricao":"gasto mensal do cliente",
        "tipo_estatistico":"quantitativa continua"
    },
    "churned":{
        "descricao":"indica se o cliente cancelou a assinatura",
        "tipo_estatistico":"qualitativa nominal binaria"
    }

}



df_dicionario=pd.DataFrame(
    dicionario_variaveis
).T


print("\n DICIONARIO DE VARIAVIES:\n")
print(df_dicionario.to_string(index=False))


# =====================================
# ANALISE DE FREQUENCIAS
# =====================================


print("\n FREQUENCIA DE GENERO")

frequencia_genero=df["Gender"].value_counts()
print(frequencia_genero)

print("\n FREQUENCIA RELATIVA DE GENERO (%):")

frequencia_relativa_genero=(
    df["Gender"].value_counts(normalize=True)*100
)

print(frequencia_relativa_genero)

print("\n FREQUENCIA ABSOLUTA DE REGIAO:")

frequencia_regiao=df["Region"].value_counts()
print(frequencia_regiao)

print("\n FREQUENCIA RELATIVA DE REGIAO (%):")

frequencia_relativa_regiao=(
    df["Region"].value_counts(normalize=True)*100
)

print(frequencia_relativa_regiao)

print("\n FREQUENCIA ABSOLUTA DE METODOS DE PAGAMENTOS:")

frequencia_pagamento=df["Payment_Method"].value_counts()
print(frequencia_pagamento)

print("\n FREQUENCIA RELATIVA (%) DE METODOS DE PAGAMENTOS:")
frequencia_relativa_pagamento=(
    df["Payment_Method"].value_counts(normalize=True)*100
)
print(frequencia_relativa_pagamento)

print("\nFREQUENCIA ABSOLUTA DE CHURN:")
frequencia_churn=df["Churned"].value_counts()
print(frequencia_churn)

print("\n FREQUENCIA RELATIVA DE CHURN(%):")
frequencia_relativa_churn=(
    df["Churned"].value_counts(normalize=True)*100
)
print(frequencia_relativa_churn)
print(df["Churned"].unique())
print(df.groupby("Churned")["Monthly_Spend"].mean())


print("\n IDADE MINIMA:")
print(df["Age"].min())
print("\n IDADE MAXIMA:")
print(df["Age"].max())


#CRIANDO AS FAIXAAS PARA AGE

df["Faixa_Etaria"]=pd.cut(
    df["Age"],
    bins=[18,30,40,50,60,100],
    labels=[
       "18-29",
       "30-39",
       "40-49",
       "50-59",
       "60+"
    ],
    right=False
)
print(df[["Age","Faixa_Etaria"]].head(10))

# =====================================
# DISTRIBUICAO DE FREQUENCIA - AGE
# =====================================

# FREQUENCIA ABSOLUTA

frequencia_faixa_etaria = (
    df["Faixa_Etaria"]
    .value_counts()
    .sort_index()
)

print("\n FREQUENCIA ABSOLUTA DE FAIXA ETARIA:")
print(frequencia_faixa_etaria)

# FREQUENCIA RELATIVA

frequencia_relativa_faixa = (
    df["Faixa_Etaria"]
    .value_counts(normalize=True)
    .sort_index()
    * 100
).round(2)



print("\n FREQUENCIA RELATIVA DE FAIXA ETARIA (%):")
print(frequencia_relativa_faixa)


print("\n INTERPRETAÇÃO ESTATISTICA:")
print("\n A distribuição etaria dos clientes apresenta"
      "comportamento relativamente equilibrado entre"
      "as faixas analisadas.")
print("\n A faixa de 18 a 29 anos apresenta a maior parcela da base de clientes, correspondendo a aproximadamente 22,48% dos registros.")
print("\n As demais faixas etarias apresentam participações muito proximas,indicando ausencia de concentracao excessiva em um unico grupo de idade.")
print("\n Os resultados sugerem que a plataforma atende clientes de diferentes perfis etarios de forma relativamente uniforme.")


#SATISFACTION_SCORE
#satisfação do cliente

print("\nSATISFACAO MINIMA:")
print(df["Satisfaction_Score"].min())
print("\nSATISFACAO MAXIMA:")
print(df["Satisfaction_Score"].max())

# ========================================
# CLASSES DE SATISFAÇÃO
# ========================================

df["Faixa_Satisfacao"]=pd.cut(
    df["Satisfaction_Score"],
    bins=[1,4,8,11],
    labels=[
        "Baixa",
        "Media",
        "Alta"
    ],
    right=False
)

print(
    df[
        ["Satisfaction_Score",
         "Faixa_Satisfacao"]
    ].head(10)
)


# =======================================
# FREQUENCIA ABSOLUTA DE SATISFAÇÃO
# =======================================

frequencia_satisfacao=(
    df["Faixa_Satisfacao"].value_counts().sort_index()
)

print("\n FREQUENCIA ABSOLUTA DE SATISFACAO:")
print(frequencia_satisfacao)


# ========================================
# FREQUENCIA RELATIVA DE SATISFACAO
# ========================================

frequencia_relativa_satisfacao=(
    df["Faixa_Satisfacao"].value_counts(normalize=True).sort_index()*100).round(2)
print("\nFREQUENCIA RELATIVA DE SATISFACAO (%):")
print(frequencia_relativa_satisfacao)


print("\n INTERPRETAÇÃO ESTATISTICA:")
print("\n A categoria de satisfação predominante foi media,representando 41% dos clientes.")
print("\n  Os resultados sugerem que a maioria dos usuarios apresentam nivel intermediario de satisfação com o serviço.")
print("\n Clientes com alta satisfação representam 30,2% da base analisada.")
print("\n Por outro lado,28,8% dos clientes apresentam baixa satisfação, indicando possiveis oportunidades de melhoria na experiencia oferecida pela plataforma.")
print("\n Somando as categorias Media e alta, observa-se que 71,2% dos clientes nao demonstram niveis criticos de insatisfação.")

# ====================================
# ANALISE DE MONTHLY_SPEND
# ====================================

print("\n GASTO MINIMO:")
print(df["Monthly_Spend"].min())
print("\n GASTO MAXIMO:")
print(df["Monthly_Spend"].max())
#qual o maior e menor valor gasto?

#VAMOS  DESCOBRIR QUANTOS VALORES NEGATIVOS EXISTEM

print("\n QUANTIDADE  DE GASTOS NEGATIVOS:")
print((df["Monthly_Spend"]<0).sum())


#DESCOBRIR A DISTRIBUIÇÃO DOS GASTOS. ENTENDER O COMPORTAMENTO DA VARIAVEL

print("\n MEDIA DE GASTO:")
print(round(df["Monthly_Spend"].mean(),2))
print("\n MEDIANA DE GASTO:")
print(round(df["Monthly_Spend"].median(),2))

#a decisao sempre deve ser baseada nos dados

# ===============================
# CLASSES DE GASTO MENSAL
# ===============================

df["Faixa_gasto"]=pd.cut(
    df["Monthly_Spend"],
    bins=[-10,30,60,200],
    labels=[
        "Baixo",
        "Medio",
        "Alto"
    ],
    right=False
)

print(df[["Monthly_Spend","Faixa_gasto"]].head(10))


#FREQUENCIA ABSOLUTA DE GASTO

# ====================================
# FREQUENCIA ABSOLUTA DE GASTO
# =====================================

frequencia_gasto=(
    df["Faixa_gasto"].value_counts().sort_index()
)

print("\n FREQUENCIA ABSOLUTA DE GASTO:")
print(frequencia_gasto)

frequencia_relativa_gasto=(
    df["Faixa_gasto"].value_counts(normalize=True).sort_index()*100
).round(2)
print("\n FREQUENCIA RELATIVA DE GASTO (%):")
print(frequencia_relativa_gasto)


print("\n INTERPRETAÇÃO ESTATISTICA:\n")
print("\n A distribuição dos gastos mensais apresenta forte concentração na faixa intermediaria.\n Aproximidamente 88,40% dos clientes possuem gasto mensal entre R$ 30 e R$ 60. \n Esse resultado sugere um comportamento de consumo relativamente homogeneo entre os usuarios analisados.\n Os grupos de baixo e alto gasto representam parcelas menores da base. \n Clientes de baixo gasto representam 3,46%, enquanto clientes de alto gasto representam 8,14% do total.  ")

#TABELA PROFISSIONAL DE DISTRIBUICAO ESTATISCA COM CLASSES

#criando o dataframe

tabela_gasto=pd.DataFrame({
    "Classe":[
        "Baixo",
        "Medio",
        "Alto"
    ],
    "Intervalo":[
        "-10 a 29,99",
        "30 a 59,99",
        "60+"
    ],
    "Frequencia":[
        173,
        4420,
        407
    ],
    "Percentual(%)":[
        3.46,
        88.40,
        8.14
    ]

})

#monstrando a tabela desse dataframe
print("\n TABELA DE DISTRIBUICAO DOS GASTOS:\n")
print(tabela_gasto.to_string(index=False))
      

#TEMPO DE ASSINATURA DO CLIENTE
#vai mostrar a fidelizacao,retencao,tempo de permanencia


print("\n ASSINATURA MINIMA:")
print(df["Subscription_Length"].min())
print("\n ASSINATURA MAXIMA:")
print(df["Subscription_Length"].max())

#criacao das classes
# =====================================
# CLASSES DE TEMPO DE ASSINATURA
# =====================================

df["Faixa_Assinatura"]=pd.cut(
    df["Subscription_Length"],
    bins=[1,13,25,37,60],
    labels=[
        "Recente",
        "Intermediario",
        "Antigo",
        "Muito Antigo"
    ],
    right=False
)

print(df[["Subscription_Length","Faixa_Assinatura"]].head())
#DISTRIBUICAO DE FREQUENCIA DAS CLASSES

#frequencia absoluta
frequencia_assinatura=(
    df["Faixa_Assinatura"].value_counts().sort_index()
)
print("\n FREQUENCIA ABSOLUTA DE TEMPO DE ASSINATURA:")
print(frequencia_assinatura)
#quantos clientes existem em cada faixa de permanencia
frequencia_relativa_assinatura=(
    df["Faixa_Assinatura"].value_counts(normalize=True).sort_index().mul(100).round(2)
)
print("\n FREQUENCIA RELATIVA DE TEMPO DE ASSINATURA (%):")
print(frequencia_relativa_assinatura)

print("\n INTERPRETAÇÃO ESTATISTICA:\n")
print("A distribuição do tempo de assinatura apresenta uma concentração maior na faixa de clientes muito antigos.\n Aproximadamente 38% dos clientes possuem mais de 37 meses de permanencia na plataforma. \n As faixas recente, intermediario e antigo apresentam distribuições semelhantes,todas proximas de 20%.\n Esse resultado sugere uma boa capacidade de retenção de clientes ao longo do tempo. ")
#criando o dataframe

tabela_assinatura=pd.DataFrame({
    "Classe":[
        "Recente",
        "Intermediario",
        "Antigo",
        "Muito antigo"
    ],
    "Intervalo":[
       "1-12 meses",
       "13-24 meses",
       "25-36 meses",
       "37-59 meses"

    ],
    "Frequencia":[
        1029,
        1048,
        1023,
        1900
    ],
    "Percentual(%)":[
        20.58,
        20.96,
        20.46,
        38.00
    ]
})
print("\n TABELA DE DISTRIBUIÇÃO DO TEMPO DE ASSINATURA:\n")
print(tabela_assinatura.to_string(index=False))

#começando a fazer os graficos representativos dos resultados das variaveis

# ===================================
# GRAFICO DE GENERO
# ===================================
print("\n INTERPRETAÇÃO ESTATÍSTICA:\n")


frequencia_genero=df["Gender"].value_counts()
plt.figure(figsize=(8,5))
#quero uma figura para desenhar
#criando as barras
barras=plt.bar(
    frequencia_genero.index,
    frequencia_genero.values,
    width=0.4,
    color="steelblue"
)
for barra in barras:
    altura=barra.get_height()
    plt.text(
        barra.get_x()+ barra.get_width()/2,
        altura,
        f"{int(altura)}",
        ha="center",
        va="bottom"
    )
#titulo 
plt.title(
    "Distribuição de clientes por Gênero"
)


#eixo x
plt.xlabel("Gênero")

#eixo y
plt.ylabel("Quantidade de clientes")

plt.savefig(
    "graficos/grafico_genero.png",
    dpi=300,
    bbox_inches="tight"
)

print("A distribuição dos clientes por genero apresenta comportamento bastante equilibrado entre as categorias analisadas.\n As proporções observadas são semelhantes, indicando que não existe predominancia significativa de um unico genero na base de clientes.\n Esse resultado sugere que a plataforma atende de forma relativamente homogenea os diferentes grupos representados no conjunto de dados.\n A ausencia de forte concentração em uma unica categoria contribui para analises mais representativas e reduz possiveis vieses relacionados a composição da amostra.\n")

# ============================
# GRAFICO DE REGIAO 
# ============================

frequencia_regiao=(
    df["Region"].value_counts()
)
plt.figure(figsize=(8,5))
barras=plt.bar(
    frequencia_regiao.index,
    frequencia_regiao.values,
    width=0.5,
    color="steelblue"
)
for barra in barras:
    altura=barra.get_height()
    plt.text(
        barra.get_x()+barra.get_width()/2,
        altura,
        f"{int(altura)}",
        ha="center",
        va="bottom"
    )
plt.title(
    "Distribuição de clientes por regiao"
)
plt.xlabel("Região")
plt.ylabel("Quantidade de clientes")
plt.savefig(
    "graficos/grafico_regiao.png",
    dpi=300,
    bbox_inches="tight"
)

print("A distribuição dos clientes entre as regioes apresenta comportamento relativamente equilibrado.\n Embora existam pequenas diferenças entre as categorias,nenhuma regiao concentra uma parcela excessivamente superior da base analisada.\n Esse resultado sugere que a plataforma possui presença distribuida entre as diferentes regioes atendidas.\n A ausencia de forte concentração regional indica que o comportamento observado no conjunto de dados nao esta associado predominantemente a uma unica localizacao geografica.\n ")

#==============================
# GRAFICO DE PAYMENT_METHOD
# =============================

frequencia_pagamento=(
    df["Payment_Method"].value_counts()
)
plt.figure(figsize=(8,5))
barras=plt.bar(
    frequencia_pagamento.index,
    frequencia_pagamento.values,
    width=0.5,
    color="steelblue"
)
for barra in barras:
    altura=barra.get_height()
    plt.text(
        barra.get_x()+barra.get_width()/2,
        altura,
        f"{int(altura)}",
        ha="center",
        va="bottom"
    )
plt.title(
    "Distribuição dos Métodos de pagamento"
)
plt.xlabel(
    "Método de pagamento"
)
plt.ylabel(
    "Quantidade de clientes"
)
plt.savefig(
    "graficos/grafico_payment_method.png",
    dpi=300,
    bbox_inches="tight"
)

print("A distribuicao dos metodos de pagamentos apresenta comportamento bastante equilibrado entre as categorias analisadas.\n O método Debit Card possui a maior frequencia,com 1697 clientes (33,94%),seguido por PayPal com 1673 clientes (33,46%) e credit card com 1630 clientes (32,60%).\n As diferenças observadas são pequenas,indicando que não existe dependencia significativa de um unico metodo de pagamento por parte dos clientes.\n Esse resultado sugere diversidade nas preferencias de pagamento e reduz o risco operacional associado a concentração em um unico metodo.\n ")

# ===================================
#  GRÁFICO DE CHURN
# ===================================

frequencia_churn=(
    df["Churned"].value_counts().sort_index()
)
plt.figure(figsize=(8,5))
rotulos=[
        "Permaneceu",
        "Cancelou"
    ]
barras = plt.bar(
    rotulos,
    frequencia_churn.values,
    width=0.5,
    color="steelblue"
)

for barra in barras:
    altura=barra.get_height()
    
    plt.text(
        barra.get_x()+barra.get_width()/2,
        altura,
        f"{int(altura)}",
        ha="center",
        va="bottom"
    )
plt.title(
"Distribuição de cancelamentos"
    )
plt.xlabel(
        "Situação do cliente"
    )
plt.ylabel(
        "Quantidade de Clientes"
    )
plt.savefig(
        "graficos/grafico_churn.png",
        dpi=300,
        bbox_inches="tight"
    )
    

print(
    "A análise do churn indica que a maioria dos clientes permanece na plataforma.Dos 5000 clientes analisados,2760 permaneceram ativos, representando 55,2% da base.\n Por outro lado,2240 clientes cancelaram o serviço,correspondendo a 44,8% do total.\n Apesar da predominancia de clientes ativos,a taxa de cancelamento observada é elevada e merece atenção,uma vez que se aproxima da metade da base analisada.\n"
)

# ==============================
# GRAFICO DE FAIXA_ETARIA
# ==============================

frequencia_faixa_etaria=(
    df["Faixa_Etaria"].value_counts().sort_index()
)
plt.figure(figsize=(8,5))
barras=plt.bar(
    frequencia_faixa_etaria.index,
    frequencia_faixa_etaria.values,
    width=0.5,
    color="steelblue"
)
for barra in barras:
    altura=barra.get_height()
    plt.text(
        barra.get_x()+barra.get_width()/2,
        altura,
        f"{int(altura)}",
        ha="center",
        va="bottom"
    )
plt.title(
    "Distribuição por faixa etaria"
)
plt.xlabel(
    "Faixa etária"
)
plt.ylabel(
    "Quantidade de clientes"
)
plt.savefig(
    "graficos/grafico_faixa_etaria.png",
    dpi=300,
    bbox_inches="tight"
)
print("Existe uma leve predominancia de clientes entre 18 a 29  anos. Mas as demais faixas etárias apresentam distribuição bastante equilibrada.\n As demais faixas etárias apresentam participações muito próximas entre si,todas em torno de 19%.\n Esse resultado sugere que a plataforma atende clientes de diferentes idades,sem concentração excessiva em um unico grupo etário.")

# =============================
# GRAFICO DE SATISFAÇAO
# =============================

frequencia_satisfação=(
    df["Faixa_Satisfacao"].value_counts()
)
plt.figure(figsize=(8,5))
barras=plt.bar(
    frequencia_satisfacao.index,
    frequencia_satisfacao.values,
    width=0.5,
    color="steelblue"
)
for barra in barras:
    altura=barra.get_height()
    plt.text(
        barra.get_x()+barra.get_width()/2,
        altura,
        f"{int(altura)}",
        ha="center",
        va="bottom"
    )
plt.title(
    "Distribuição do nivel de satisfacao"
)
plt.xlabel(
    "Faixa de satisfacao"
)
plt.ylabel(
    "Quantidade de clientes"
)
plt.savefig(
    "graficos/grafico_satisfacao.png",
    dpi=300,
    bbox_inches="tight"
)

print("A maior parcela dos clientes encontra-se na faixa de satisfação média,representando aproximadamente 41% da base analisada.\n As categorias de baixa e alta satisfação apresentam participações semelhantes, correspondendo a 28,8% e 30,2% dos clientes,respectivamente.\n Esse resutado sugere que a maior parte dos usuarios possui percepção intermediaria sobre o serviço,sem predominancia expressiva de avaliações extremamente positivas ou extremamente negativas.")

# =========================
# GRAFICO DE FAIXA_GASTO
# =========================

frequencia_gasto=(
    df["Faixa_gasto"].value_counts().reindex(
        ["Baixo","Medio","Alto"]
    )
)
plt.figure(figsize=(8,5))

barras=plt.bar(
    frequencia_gasto.index,
    frequencia_gasto.values,
    width=0.5,
    color="steelblue"
)

plt.bar_label(
    barras,
    padding=3,
    fontsize=10
)

plt.title(
    "Distribuição dos gastos mensais"
)
plt.xlabel(
    "Faixa de gasto"
)
plt.ylabel(
    "Quantidade de clientes"
)
plt.ylim(
    0,
    frequencia_gasto.max()*1.10
)
plt.savefig(
    "graficos/grafico_faixa_gasto.png",
    dpi=300,
    bbox_inches="tight"
)

print("A distribuição dos gastos mensais apresenta forte concentração na faixa intermediaria.\n Aproximadamente 88,4% dos clientes possuem gasto mensal entre R$ 30 a R$ 60. \n Os grupos de baixo e alto gasto representam parcelas menores da base analisada.\n Clientes de baixo gasto representam 3,46%, enquanto clientes de alto gasto representam 8,14% do total. \n Esse resultadoo sugere um comportamento de consumo relativamente homogeneo entre os usuarios analisados.\n")

# ==================================
# GRAFICO DE FREQUENCIA_ASSINATURA
# ==================================

frequencia_assinatura=(
    df["Faixa_Assinatura"].value_counts().reindex(
        [
            "Recente",
            "Intermediario",
            "Antigo",
            "Muito Antigo"
        ]
    )
)

plt.figure(figsize=(8,5))
barras=plt.bar(
    frequencia_assinatura.index,
    frequencia_assinatura.values,
    width=0.5,
    color="steelblue"
)
plt.bar_label(
    barras,
    padding=3,
    fontsize=10
)
plt.title(
    "Distribuição do tempo de assinatura"
)
plt.xlabel(
    "Faixa de assinatura"
)
plt.ylabel(
    "Quantidade de clientes"
)
plt.ylim(
    0,
    frequencia_assinatura.max()*1.19
)
plt.savefig(
    "graficos/grafico_faixa_assinatura.png",
    dpi=300,
    bbox_inches="tight"
)

print("A distribuição do tempo de assinatura apresenta concentração na faixa de clientes muito antigos.\n A categoria 'Muito Antigo' representa aproximadamente 38% da base analisada, sendo a faixa muito frequente.\n As categorias Recente,Intermediario e Antigo apresentam proporções bastante semelhantes, proximas de 20% cada. \n Esse resultado sugere uma capacidade relevante de retenção de clientes ao longo do tempo.\n A elevada participação de assinantes com  longo periodo de permanencia indica a existencia de uma parcela consolidada de usuarios na plataforma.\n  ")




#CHURN X  FAIXA_SATISFACAO
#O QUE ESTA ASSOCIADO AO CANCELAMENTO
#CLIENTES INSATISFEITOS CANCELAM MAIS?

print("\nTABELA CRUZADA: SATISFACAO X CHURN\n")

tabela_satisfacao_churn = pd.crosstab(
    df["Faixa_Satisfacao"],
    df["Churned"]
)

# Renomeando as colunas para melhorar a leitura
tabela_satisfacao_churn.columns = [
    "Permaneceu",
    "Cancelou"
]

print(tabela_satisfacao_churn)

# --------------------------------------------------

# OBS:
# A frequência absoluta sozinha pode enganar.
# Precisamos analisar os percentuais dentro de cada faixa.

print("\nPERCENTUAL DE CHURN POR FAIXA DE SATISFACAO:\n")

percentual_satisfacao_churn = pd.crosstab(
    df["Faixa_Satisfacao"],
    df["Churned"],
    normalize="index"
) * 100

# Renomeando as colunas
percentual_satisfacao_churn.columns = [
    "Permaneceu",
    "Cancelou"
]

print(
    percentual_satisfacao_churn.round(2)
)

# --------------------------------------------------

print("\nINTERPRETACAO ESTATISTICA:\n")

print(
    "A analise evidencia forte associacao entre satisfacao e cancelamento do servico.\n"
    "Clientes classificados com baixa satisfacao apresentaram taxa de churn de 100%, indicando que todos os usuarios desse grupo cancelaram a plataforma.\n"
    "Nas faixas de satisfacao media e alta, aproximadamente 77% dos clientes permaneceram ativos, enquanto cerca de 23% cancelaram o servico.\n"
    "Os resultados sugerem que a satisfacao do cliente exerce influencia direta sobre a retencao, sendo um dos fatores mais relevantes para o churn observado na base analisada."
)

# TEMPORARIO
# Remover quando formos continuar o projeto
#CRIACAO DO GRAFICO CHURN XFAIXA_SATISFACAO

ax = percentual_satisfacao_churn.plot(
    kind="bar",
    figsize=(8,5),
    width=0.7
)
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.1f%%",
        padding=3
    )
plt.title(
    "Churn por faixa de satisfacao"
)
plt.ylabel(
    "Percentual (%)"
)
plt.legend(
    title="Situacao"
)
plt.tight_layout()
plt.savefig(
    "graficos/grafico_churn_satisfacao.png",
    dpi=300,
    bbox_inches="tight"
)

print("A satisfação do cliente apresenta forte relação com o cancelamento do serviço.\n Clientes com baixa satisfação possuem probabilidade extremamente elevada de churn, enquanto clientes com satisfação media e alta apresentam taxas de permanencia proximas de 77%.\n")

#CHRUN X FAIXA_GASTO 
#CLIENTES QUE GASTAM MAIS DINHEIRO SAO MAIS FIEIS OUUU CLIENTES QUE GASTAM MAIS TAMBEM CANCELAM?

print("\n TABELA CRUZADA: GASTO X CHURN\n")

tabela_gasto_churn=pd.crosstab(
    df["Faixa_gasto"],
    df["Churned"]
)
tabela_gasto_churn.columns=[
    "Permaneceu",
    "Cancelou"
]
print(tabela_gasto_churn)

print("\nPERCENTUAL DE CHURN POR FAIXA DE GASTO:\n")

percentual_gasto_churn = pd.crosstab(
    df["Faixa_gasto"],
    df["Churned"],
    normalize="index"
) * 100

percentual_gasto_churn.columns = [
    "Permaneceu",
    "Cancelou"
]

print(
    percentual_gasto_churn.round(2)
)

ax=percentual_gasto_churn.plot(
    kind="bar",
    figsize=(8,5),
    width=0.7
)
# ========================================
# GRAFICO : CHURN POR FAIXA DE GASTO
# ========================================
for container in ax.containers:
    labels = [
        f"{barra.get_height():.1f}%"
        for barra in container
    ]

    ax.bar_label(
        container,
        labels=labels,
        padding=3,
        fontsize=10
    )
plt.title(
     "Churn por Faixa de Gasto"
 )
plt.xlabel(
    "Faixa de Gasto"
)
plt.ylabel(
    "Percentual (%)"
)
plt.legend(
    title="Situacao do Cliente"
)
plt.tight_layout()
plt.savefig(
    "graficos/grafico_churn_gasto.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()


#CHURN X FAIXA_ASSINATURA
#CLIENTES ANTIGOS SAO MAIS FIEIS?
print("\n TABELA CRUZADA: TEMPO DE ASSINATURA X CHURN\n")

tabela_assinatura_churn=pd.crosstab(
    df["Faixa_Assinatura"],
    df["Churned"]
)
tabela_assinatura_churn.columns=[
    "Permaneceu",
    "Cancelou"
]
print(tabela_assinatura_churn)

#CRIACAO DA TABELA PERCENTUA DE ASSINATURA X CHURN

print("\n PERCENTUAL DE CHURN POR FAIXA DE ASSINATURA:\n")

percentual_assinatura_churn=pd.crosstab(
    df["Faixa_Assinatura"],
    df["Churned"],
    normalize="index"
)*100

#renomeando as colunas
percentual_assinatura_churn.columns=[
    "Permaneceu",
    "Cancelou"
]
print(percentual_assinatura_churn.round(2))

print("\n INTERPRETAÇÃO ESTATISTICA:\n")
print(" A análise indica que o tempo de assinatura apresenta pouca influencia sobre o cancelamento dos clientes.\n  As taxas de churn permaneceram bastante semelhantes entre todas as faixas de tempo de permanencia na plataforma, variando entre 43,13% e 46,92%.\n Esse resultado sugere que clientes mais antigos nao apresentam,necessariamente, menor probabilidade de cancelar o serviço.\n Assim,nesta base de dados, o tempo de assinatura não se mostrou um fator determinante para explicar o churn.\n")

#construcao do grafico
plt.figure(figsize=(8,5))
ax=percentual_assinatura_churn.plot(
    kind="bar",
    width=0.7,
    figsize=(8,5)
)
#adicionando os percentuais nas barras
for container in ax.containers:
    labels=[
        f"{barra.get_height():.1f}%"
        for barra in container
    ]
    ax.bar_label(
        container,
        labels=labels,
        padding=3,
        fontsize=10
    )
plt.title(
    "Churn por Faixa de Assinatura"
)
plt.xlabel(
    "Faixa de Assinatura"
)
plt.ylabel(
    "Percentual(%)"
)
plt.legend(
    title="Situação"
)
plt.tight_layout()
plt.savefig(
    "graficos/grafico_churn_assinatura.png",
    dpi=300,
    bbox_inches="tight"
)


#CHURN X REGIAO
#TABELA CRUZADA ESTÁ RESPONDENDO QUANTOS CLIENTES PERMANECERAM E QUANTOS CANCELARAM EM CADA REGIAO?

print("\n TABELA CRUZADA: REGIAO X CHURN\n")

tabela_regiao_churn = pd.crosstab(
    df["Region"],
    df["Churned"]
)

# Renomeando as colunas
tabela_regiao_churn.columns = [
    "Permaneceu",
    "Cancelou"
]

print(tabela_regiao_churn)
#a regiao onde o cliente mora influencia a  chance  de ele cancelar o serviço?
#DENTRO DE CADA REGIAO, QUAL PERCENTUAL CANCELOU?

print("\nPERCENTUAL DE CHURN POR REGIÃO:\n")

percentual_regiao_churn = pd.crosstab(
    df["Region"],
    df["Churned"],
    normalize="index"
) * 100

# Renomeando as colunas
percentual_regiao_churn.columns = [
    "Permaneceu",
    "Cancelou"
]

print(percentual_regiao_churn.round(2))
print("\n INTERPRETAÇÃO ESTATISTICA:\n")
print("A analise mostra pequenas variações nas taxas de churn entre as diferentes regioes. A regiao North apresentou o maior percentual de cancelamento (47,06%),enquanto  a regiao East apresentou o menor (42,51%). Entretanto, a diferença entre as regioes foi de aproximadamente 4,5 pontos percentuais, indicando que a localização geografica dos clientes exerce pouca influencia sobre o comportamento de cancelamento quando comparada a outras variaveis analisadas,como satisfacao e faixa de gasto.\n")
#CONSTRUÇÃO DO GRAFICO BIVARIADO
plt.figure(figsize=(8,5))

ax = percentual_regiao_churn.plot(
    kind="bar",
    width=0.7,
    figsize=(8,5)
)

# Adicionando os percentuais nas barras
for container in ax.containers:

    labels = [
        f"{barra.get_height():.1f}%"
        for barra in container
    ]

    ax.bar_label(
        container,
        labels=labels,
        padding=3,
        fontsize=10
    )

plt.title(
    "Churn por região"
)

plt.xlabel(
    "Região"
)

plt.ylabel(
    "Percentual (%)"
)

plt.legend(
    title="Situação"
)

plt.tight_layout()

plt.savefig(
    "graficos/grafico_churn_regiao.png",
    dpi=300,
    bbox_inches="tight"
)


#CHURN X METODO DE PAGAMENTO
#O METODO DE PAGAMENTO INFLUENCIA A CHANCE DE UM CLIENTE CANCELAR O SERVIÇO?

print("\n TABELA CRUZADA: MÉTODO DE PAGAMENTO X CHURN\n")
#QUANTOS CLIENTES PERMANECERAM E QUANTOS CANCELARAM PARA CADA METODO DE PAGAMENTO?
tabela_pagamento_churn = pd.crosstab(
    df["Payment_Method"],
    df["Churned"]
)

# Renomeando as colunas

tabela_pagamento_churn.columns = [
    "Permaneceu",
    "Cancelou"
]

print(tabela_pagamento_churn)
print("\n PERCENTUAL DE CHURN POR MÉTODO DE PAGAMENTO:\n")

percentual_pagamento_churn = pd.crosstab(
    df["Payment_Method"],
    df["Churned"],
    normalize="index"
) * 100

# Renomeando as colunas
percentual_pagamento_churn.columns = [
    "Permaneceu",
    "Cancelou"
]

print(percentual_pagamento_churn.round(2))
print("\n INTERPRETAÇÃO ESTATISTICA:\n")
print("A analise indica que o metodo de pagamento apresenta pouca influencia sobre o comportamento de churn dos clientes. Os tres metodos analisados apresentaram taxas de cancelamento bastante semelhantes,variando entre aproximadamente 44% e 45%. A diferença observada foi de cerca de 1 ponto percentual, indicando que a forma de pagamento nao representa um fator relevante para explicar o cancelamento do serviço nesta base de dados.\n  ")
#CONSTRUCAO DO GRAFICO BIVARIADO 
#EXISTE ALGUMA REFERENCIA RELEVANTE ENTRE OS METODOS DE PAGAMENTOS?
plt.figure(figsize=(8,5))

ax = percentual_pagamento_churn.plot(
    kind="bar",
    width=0.7,
    figsize=(8,5)
)

# Adicionando os percentuais nas barras
for container in ax.containers:

    labels = [
        f"{barra.get_height():.1f}%"
        for barra in container
    ]

    ax.bar_label(
        container,
        labels=labels,
        padding=3,
        fontsize=10
    )

plt.title(
    "Churn por método de pagamento"
)

plt.xlabel(
    "Método de pagamento"
)

plt.ylabel(
    "Percentual (%)"
)

plt.legend(
    title="Situação",
    loc="upper left",
    bbox_to_anchor=(1.02,1)
)

plt.tight_layout(rect=[0,0,0.88,1])

plt.savefig(
    "graficos/grafico_churn_pagamento.png",
    dpi=300,
    bbox_inches="tight"
)

print("\n CONCLUSÃO GERAL DA ANALISE BIVARIADA:\n")
print("A analise bivariada permitiu identificar quais variaveis apresentaram maior relação com o churn do clientes.Os resultados indicam que a faixa de satisfação e a faixa de gasto mensal foram os fatores que demonstraram maior influencia sobre o cancelamento do serviço.Em contrapartida, tempo de assinatura, regiao e metodo de pagamento apresentaram diferenças pequenas entre os grupos, sugerindo baixa capacidade de explicar o churn nesta base de dados.Esses resultados fornecem direcionamentos importantes para estrategias de retenção de clientes, indicando que ações voltadas para a melhoria da experiencia do usuario e do valor percebido pelo serviço tendem a produzir maior impacto na redução do churn.")

plt.show()
exit()




















