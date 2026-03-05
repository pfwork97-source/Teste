import streamlit as st

st.title("🚀 Dashboard Superstore 4 - Versão 2")

# Sidebar com filtros
st.sidebar.header("🔧 Filtros")
ano = st.sidebar.slider("Ano:", 2018, 2023, 2020)
categoria = st.sidebar.multiselect("Categorias:", ["Furniture", "Office Supplies", "Technology"])

# KPIs em colunas
col1, col2, col3 = st.columns(3)
col1.metric("💼 Total Pedidos", "9.994")
col2.metric("📈 Crescimento", "+15%", "+20%")
col3.metric("⭐ Satisfação", "4.7/5")

# Dados simulados
vendas_por_categoria = {
    "Furniture": 450000,
    "Office Supplies": 720000, 
    "Technology": 850000
}

st.header("📊 Vendas por Categoria")
if categoria:
    for cat in categoria:
        st.metric(cat, f"€ {vendas_por_categoria.get(cat, 0):,}")
else:
    for cat, valor in vendas_por_categoria.items():
        st.metric(cat, f"€ {valor:,}")

st.header("🎯 Progresso Anual")
progresso = st.progress(0.75)
st.caption(f"{ano} - 75% do objetivo")
