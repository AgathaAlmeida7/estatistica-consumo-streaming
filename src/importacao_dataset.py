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


