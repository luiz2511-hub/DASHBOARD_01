import streamlit as st
import pandas as pd
import plotly.express as px  

#Configurando a Página
# Define o título da página, o ícone e o layout para ocupar a largura inteira.
st.set_page_config(
    page_title="Prática de Dashboard de Salários na Área de Dados",
    page_icon="📊",
    layout="wide",  
) 

df = pd.read_csv("dados_salarios_limpo.csv") 

#CRIA UMA BARRA LATERAL PARA FILTROS 
st.sidebar.header("🔍 Filtros")

# Filtro de Ano
idades_disponiveis = sorted(df['IDADE'].unique())
idade_selecionados = st.sidebar.multiselect("IDADES", idades_disponiveis, default= idades_disponiveis) 

# Filtro de Senioridade
senioridades_disponiveis = sorted(df['SENIORIDADE'].unique())
senioridades_selecionadas = st.sidebar.multiselect("Senioridade", senioridades_disponiveis, default=senioridades_disponiveis) 

# Filtro de Empresas
EMPRESAS_disponiveis = sorted(df['EMPRESA'].unique())
EMPRESAS_selecionadas = st.sidebar.multiselect("Empresas", EMPRESAS_disponiveis, default=EMPRESAS_disponiveis) 

# Filtro de Formação
FORMAÇõES_disponiveis = sorted(df['FORMAÇÃO'].unique())
FORMAÇÕES_selecionadas = st.sidebar.multiselect("Formação", FORMAÇõES_disponiveis, default=FORMAÇõES_disponiveis)  

# Filtro de Região
REGIÕES_disponiveis = sorted(df['REGIAO'].unique())
REGIÕES_selecionadas = st.sidebar.multiselect("REGIÕES", REGIÕES_disponiveis, default=REGIÕES_disponiveis)  

#  Filtragem do DataFrame 
# O dataframe principal é filtrado com base nas seleções feitas na barra lateral.
df_filtrado = df[
    (df['IDADE'].isin(idades_disponiveis)) &
    (df['SENIORIDADE'].isin(senioridades_selecionadas)) &
    (df['EMPRESA'].isin(EMPRESAS_selecionadas)) &
    (df['FORMAÇÃO'].isin(FORMAÇÕES_selecionadas)) & 
    (df['REGIAO'].isin(REGIÕES_selecionadas)) 
] 

#Conteúdo Principal 
st.title("🎲 Dashboard de Análise de Salários na Área de Dados")
st.markdown("Explore os dados salariais na área de dados nos últimos anos. Utilize os filtros à esquerda para refinar sua análise.")  

#CRIANDO METRICAS PRINCIPAIS (KPIS)
st.subheader("Métricas gerais (Salário em R$)")

if not df_filtrado.empty:
    salario_medio = df_filtrado['SALARIO'].mean()
    salario_maximo = df_filtrado['SALARIO'].max()
    total_registros = df_filtrado.shape[0]
    cargo_mais_frequente = df_filtrado['CARGO'].mode()[0]
else:
    salario_medio = salario_maximo = total_registros = 0
    cargo_mais_frequente = ""

col1, col2, col3, col4 = st.columns(4)

# KPI 1 – média salarial
col1.metric("Salário médio", f"R$ {salario_medio:,.0f}")

# KPI 2 – maior salário
col2.metric("Salário máximo", f"R$ {salario_maximo:,.0f}")

# KPI 3 – quantidade de registros
col3.metric("Total de registros", total_registros)

# KPI 4 – cargo mais comum
col4.metric("Cargo mais frequente", cargo_mais_frequente)

st.markdown("---") 
 
# Agrupa os dados por cargo e calcula a média salarial
salario_por_cargo = (
    df_filtrado
    .groupby('CARGO')['SALARIO']
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

grafico_cargo = px.bar(
    salario_por_cargo,
    x='CARGO',
    y='SALARIO',
    title='Salário médio por cargo',
    labels={'SALARIO': 'Salário médio (R$)', 'CARGO': 'Cargo'}
)

st.plotly_chart(grafico_cargo, use_container_width=True) 

grafico_salarios = px.histogram(
    df_filtrado,
    x='SALARIO',
    nbins=10,
    title='Distribuição de salários',
    labels={'SALARIO': 'Faixa salarial (R$)', 'count': 'Quantidade'}
)

st.plotly_chart(grafico_salarios, use_container_width=True) 


grafico_senioridade = px.bar(
    df_filtrado['SENIORIDADE'].value_counts().reset_index(),
    x='SENIORIDADE',
    y='count',
    title='Quantidade de pessoas por senioridade',
    labels={'count': 'Quantidade', 'SENIORIDADE': 'Senioridade'}
)

st.plotly_chart(grafico_senioridade, use_container_width=True) 


salario_regiao = (
    df_filtrado
    .groupby('REGIAO')['SALARIO']
    .mean()
    .reset_index()
)

grafico_regiao = px.bar(
    salario_regiao,
    x='REGIAO',
    y='SALARIO',
    title='Salário médio por região',
    labels={'SALARIO': 'Salário médio (R$)', 'REGIAO': 'Região'}
)

st.plotly_chart(grafico_regiao, use_container_width=True) 



empresa_contagem = df_filtrado['EMPRESA'].value_counts().reset_index()
empresa_contagem.columns = ['EMPRESA', 'QUANTIDADE']

grafico_empresas = px.pie(
    empresa_contagem,
    names='EMPRESA',
    values='QUANTIDADE',
    title='Distribuição por empresa'
)

st.plotly_chart(grafico_empresas, use_container_width=True)






