import streamlit as st

from src.constantes.cores import AZUL, AZUL_ESCURO, AZUL_CLARO, VERDE, VERDE_2, VERMELHO, LARANJA, AMARELO, FUNDO, BRANCO, CINZA, BORDA 

def aplicar_estilo():
    st.markdown(
        f"""
        <style>

        .stApp {{
        
            background-color: {FUNDO};
        }}

        [data-testid="stSidebar"] {{
            background-color: linear-gradient(
                180deg,
                {AZUL_ESCURO} 0%,
                {AZUL} 100%
            );
        }}

        [data-testid="stSidebar"] * {{
            color: {BRANCO};
        }}

        .top-title {{
            background: linear-gradient(
                90deg,
                {AZUL_CLARO},
                {AZUL}
            );
            padding: 24px 28px;
            border-radius: 14px;
            color: {BRANCO};
            margin-bottom: 20px;
        }}

        .card {{
            brackground-color: {BRANCO};
            padding: 20px;
            border-radius: 14px;
            border: 1px solid {BORDA};
            box-shadow: 0 3px 10px rgba(16,42,67,0.07);
        }}

        .kpi{{
            background-color: {BRANCO};
            padding: 14px;
            border-radius: 18px;
            padding: 18px;
            border-left: 5px solid {AZUL};
            min-height: 100px;
        }}

        .kpi.green {{
            border-left-color: {VERDE};
        }}

        .kpi.red {{
            border-left-color: {VERMELHO};
        }}

        </style>
        """,
        unsafe_allow_html=True
    )