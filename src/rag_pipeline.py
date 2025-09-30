from pathlib import Path
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, StorageContext, Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.llama_cpp import LlamaCPP
import chromadb


def build_or_load_index(model_path: Path, chroma_path: Path, docs_path: Path):
    llm = LlamaCPP(
        model_path=str(model_path),
        temperature=0.1,
        max_new_tokens=512,
        context_window=4096,
        generate_kwargs={"stream": False},
    )

    embed_model = HuggingFaceEmbedding(model_name="intfloat/multilingual-e5-base")
    db = chromadb.PersistentClient(path=str(chroma_path))
    collection = db.get_or_create_collection("legal_docs")
    vector_store = ChromaVectorStore(chroma_collection=collection)

    Settings.llm = llm
    Settings.embed_model = embed_model
    Settings.node_parser = SentenceSplitter()

    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    if collection.count() == 0:
        documents = SimpleDirectoryReader(str(docs_path)).load_data()
        index = VectorStoreIndex.from_documents(
            documents,
            storage_context=storage_context,
            show_progress=True,
        )
    else:
        index = VectorStoreIndex.from_vector_store(
            vector_store,
            storage_context=storage_context,
        )

    return index
