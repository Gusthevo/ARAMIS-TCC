import streamlit as st

def apply_custom_style():
    st.markdown(
        """
        <style>
        /* =========================
           RESET E BASE
        ========================== */
        html, body, [class*="css"] {
            font-family: "Inter", "Segoe UI", system-ui, -apple-system, sans-serif;
            color: #0f172a;
        }

        body {
            background-color: #f8fafc;
        }

        .block-container {
            padding-top: 2rem;
            max-width: 1200px;
        }

        /* =========================
           TÍTULOS
        ========================== */
        h1 { font-weight: 700; letter-spacing: -0.03em; }
        h3 { 
            font-weight: 600; 
            margin: 0 !important; 
            padding: 0 !important;
            line-height: 1.2;
        }

        /* =========================
           LISTAGEM - LINHA FINA (CORRIGIDO)
           Remove o bug das bolas/caixas brancas
        ========================== */
        
        /* Container principal de cada linha do histórico */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: transparent !important; /* Força transparência total */
            border: none !important;
            border-bottom: 1px solid #e2e8f0 !important; /* Apenas a linha fina */
            border-radius: 0 !important;
            padding: 1rem 0 !important;
            margin-bottom: 0 !important;
            box-shadow: none !important;
        }

        /* Remove fundos de blocos internos que o Streamlit cria */
        div[data-testid="stVerticalBlockBorderWrapper"] > div {
            background-color: transparent !important;
            padding: 0 !important;
        }

        /* =========================
           BOTÕES (CORREÇÃO DE VISIBILIDADE)
        ========================== */
        .stButton > button {
            border-radius: 8px;
            padding: 0.5rem 1rem;
            font-weight: 600;
            transition: all 0.2s;
            background-color: #ffffff !important; /* Fundo branco fixo */
            color: #1e293b !important; /* Texto escuro */
            border: 1px solid #e2e8f0 !important;
        }

        .stButton > button:hover {
            background-color: #2563eb !important; /* Azul no hover */
            color: #ffffff !important;
            border-color: #2563eb !important;
            transform: translateY(-1px);
        }

        /* =========================
           SIDEBAR E COMPONENTES
        ========================== */
        section[data-testid="stSidebar"] {
            background-color: #ffffff;
            border-right: 1px solid #e2e8f0;
        }

        /* Ajuste para inputs não ficarem estranhos */
        input, textarea {
            border-radius: 8px !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
