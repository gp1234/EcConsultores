from pathlib import Path
from rag_pipeline import build_or_load_index
import streamlit as st
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "mistral-7b-instruct-v0.2.Q5_K_M.gguf"
DOCS_PATH = BASE_DIR / "docs"
CHROMA_PATH = BASE_DIR / "chroma"

@st.cache_resource
def load_index():
    return build_or_load_index(MODEL_PATH, CHROMA_PATH, DOCS_PATH)

index = load_index()
chat_engine = index.as_query_engine(
    system_prompt="Eres un asistente legal experto en la Constitución y leyes del Ecuador. Responde siempre en español, citando artículos cuando sea posible."
)

st.title("Asistente Legal Basado en LLM")
st.write("Hazme una pregunta sobre la Constitución del Ecuador o leyes relacionadas.")

user_query = st.text_input("Escribe tu consulta:")

if st.button("Consultar"):
    if user_query.strip():
        with st.spinner("Procesando tu consulta..."):
            response = chat_engine.query(user_query)
        st.subheader("Respuesta:")
        st.write(response.response)