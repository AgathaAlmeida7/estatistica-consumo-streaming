import pandas as pd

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

