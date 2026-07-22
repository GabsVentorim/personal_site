import streamlit as st

# Configuração da página
st.set_page_config(page_title="Portfólio | Seu Nome", page_icon="📊", layout="wide")

# Barra lateral para navegação
st.sidebar.title("Navegação")
secao = st.sidebar.radio("Ir para:", ["Sobre Mim", "Data Modeling", "Projetos Python", "Apresentações a Clientes"])

# --- SEÇÃO 1: SOBRE MIM ---
if secao == "Sobre Mim":
    st.title("👋 Olá, eu sou [Seu Nome]")
    st.subheader("Profissional focado em Python, Modelagem de Dados e Negócios")
    
    st.write("""
    Bem-vindo ao meu portfólio! Aqui você encontrará meus estudos, projetos práticos
    e apresentações voltadas para resolução de problemas reais de negócio.
    """)
    
    st.markdown("---")
    st.markdown("**Contatos:**")
    st.markdown("🔗 [LinkedIn](https://linkedin.com) | 🐙 [GitHub](https://github.com) | ✉️ email@exemplo.com")

# --- SEÇÃO 2: DATA MODELING ---
elif secao == "Data Modeling":
    st.title("🗄️ Modelagem de Dados (Data Modeling)")
    st.write("Estudos de caso focados em estruturação e arquitetura de dados.")
    
    with st.expander("Projeto 1: Modelagem Dimensional de Vendas (Star Schema)"):
        st.subheader("Contexto de Negócio")
        st.write("Estruturação de um banco de dados relacional para análise de desempenho de vendas.")
        
        # Você pode exibir uma imagem do diagrama (DER)
        # st.image("caminho_ou_url_do_diagrama.png", caption="Modelo Relacional / Star Schema")
        
        st.markdown("**Decisões de Modelagem:**")
        st.write("- Separação de tabelas Fato e Dimensão para otimização de consultas.")
        st.write("- Chaves substitutas (Surrogate Keys) aplicadas para controle histórico.")

# --- SEÇÃO 3: PROJETOS PYTHON ---
elif secao == "Projetos Python":
    st.title("🐍 Programação Python & Automação")
    st.write("Scripts, pipelines de dados (ETL) e análises.")
    
    with st.expander("Projeto 1: Pipeline de Limpeza de Dados"):
        st.write("Script desenvolvido para automação de tratamento de dados brutos.")
        
        # Exemplo de exibição de código limpo no site
        codigo_exemplo = """
import pandas as pd

def limpar_dados(df):
    df = df.dropna()
    df['data'] = pd.to_datetime(df['data'])
    return df
        """
        st.code(codigo_exemplo, language='python')

# --- SEÇÃO 4: APRESENTAÇÕES A CLIENTES ---
elif secao == "Apresentações a Clientes":
    st.title("📢 Apresentações Executive / Client-Facing")
    st.write("Entregas focadas em traduzir dados em decisões de negócio e comunicação clara.")
    
    with st.expander("Pitch de Resultados: Otimização de Processos"):
        st.write("Apresentação em slides simulando uma reunião executiva com partes interessadas (stakeholders).")
        
        # Exemplo de link ou embedding de PDF/Slides
        st.markdown("📄 [Clique aqui para abrir os Slides da Apresentação (PDF)](#)")
