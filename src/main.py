from pathlib import Path    
from rag_pipeline import build_or_load_index
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "mistral-7b-instruct-v0.2.Q5_K_M.gguf"
DOCS_PATH = BASE_DIR / "docs"
CHROMA_PATH = BASE_DIR / "chroma"

if __name__ == "__main__":
    index = build_or_load_index(MODEL_PATH, CHROMA_PATH, DOCS_PATH)
    query_engine = index.as_query_engine()
    
    question = "¿Qué establece la Constitución del Ecuador sobre el derecho al trabajo?"
    response = query_engine.query(question)
    print(response)
    