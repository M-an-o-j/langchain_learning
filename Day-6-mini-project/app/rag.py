from pathlib import Path

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores.faiss import FAISS
from langchain_text_splitters import CharacterTextSplitter


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# data/docs.txt
DATA_FILE = BASE_DIR / "data" / "docs.txt"


def get_retriever():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Knowledge file not found at: {DATA_FILE}"
        )

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    splitter = CharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    chunks = splitter.split_text(text)

    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_texts(chunks, embeddings)

    return vectorstore.as_retriever()
