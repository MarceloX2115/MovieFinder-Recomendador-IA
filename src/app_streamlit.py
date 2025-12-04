import streamlit as st
import pandas as pd
import sys
import os 

# -----------------
# ⚠️ AJUSTE CRÍTICO DE IMPORTAÇÃO (Caminho 100% Robustos) ⚠️
# -----------------

# 1. Obtém o caminho absoluto deste arquivo (src/app_streamlit.py)
CURRENT_FILE_PATH = os.path.realpath(__file__)

# 2. Sobe dois níveis para encontrar o DIRETÓRIO RAIZ do projeto.
# Ex: C:\...\Recomendação-filmes\src\app_streamlit.py -> C:\...\Recomendação-filmes
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(CURRENT_FILE_PATH), os.pardir))

# 3. Constrói o caminho completo para a pasta 'workflow'
WORKFLOW_PATH = os.path.join(ROOT_DIR, 'workflow')

# 4. Adiciona o caminho da pasta 'workflow' ao sistema de busca do Python
# Isso permite que o 'recommender_core' seja importado como um módulo normal.
if WORKFLOW_PATH not in sys.path:
    sys.path.append(WORKFLOW_PATH)

try:
    # A importação agora deve funcionar, pois o caminho está no sys.path
    from recommender_core import recomendar_filmes
except ModuleNotFoundError:
    st.error("Erro CRÍTICO: Não foi possível encontrar o arquivo 'recommender_core.py'.")
    st.markdown(f"**Caminho Esperado:** `{WORKFLOW_PATH}`")
    st.markdown("Verifique se o 'recommender_core.py' está na pasta 'workflow' e se você está rodando o script do diretório raiz.")
    st.stop()
except ImportError as e:
    st.error(f"Erro ao carregar a função 'recomendar_filmes': {e}")
    st.stop()


# -----------------
# 🖥️ INTERFACE STREAMLIT
# -----------------

st.set_page_config(page_title="MovieFinder: Recomendador Semântico", layout="wide")

st.title("🌌 MovieFinder: Seu Guia Semântico de Filmes")
st.markdown("Descreva o que você procura e nossa IA encontra a similaridade exata no nosso catálogo.")

# --- ENTRADA (Input) ---
gosto = st.text_area(
    "Conte-me sobre o filme ideal:",
    placeholder="Ex: Quero algo leve, sobre amizade e viagens no tempo, com trilha sonora otimista.",
    height=100
)

# Botão de busca
if st.button("🚀 Recomendar Filmes", type="primary"):
    if not gosto:
        st.warning("Por favor, digite uma descrição para começar a busca.")
    else:
        st.header("Resultados")
        
        # Chama a função de core
        with st.spinner('Procurando a correspondência semântica...'):
            resultados = recomendar_filmes(gosto, k=5)
            
        if resultados:
            df = pd.DataFrame(resultados)
            
            # Formatação dos resultados para exibição
            df['Similarity Score'] = df['similarity'].apply(lambda x: f"{x:.4f}")
            df = df.rename(columns={'title': 'Título do Filme', 'genre': 'Gênero'})
            df_display = df[['Título do Filme', 'Gênero', 'Similarity Score', 'synopsis']]
            
            st.success("Recomendações encontradas!")
            
            # Exibe a tabela completa
            st.dataframe(df_display, use_container_width=True)
            
        else:
            # Exibe erro se a lista estiver vazia (erro na API ou no Supabase)
            st.error("Nenhum resultado encontrado. Houve um erro na API ou na consulta. Verifique suas chaves e o log do terminal.")