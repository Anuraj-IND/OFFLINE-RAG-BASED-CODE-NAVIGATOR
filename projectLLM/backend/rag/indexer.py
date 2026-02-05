import os
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

CODE_EXT = (
    # Programming Languages
    ".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".go", ".rs", ".rb", ".php", ".cpp", ".c", ".h", ".hpp", ".cs", ".swift", ".kt", ".scala", ".clj", ".cljs", ".r", ".R",
    ".m", ".mm", ".pl", ".pm", ".lua", ".vim", ".sh", ".bash", ".zsh", ".fish", ".ps1", ".bat", ".cmd",
    ".dart", ".elm", ".ex", ".exs", ".erl", ".hrl", ".fs", ".fsx", ".ml", ".mli", ".hs", ".lhs",
    ".nim", ".cr", ".d", ".pas", ".pp", ".sql", ".rq", ".sparql", ".cypher", ".gql",
    # Web & Markup
    ".html", ".htm", ".xhtml", ".xml", ".svg", ".css", ".scss", ".sass", ".less", ".styl",
    ".vue", ".svelte", ".astro",
    # Configuration & Data Formats
    ".json", ".jsonl", ".ndjson", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".conf", ".config", ".properties", ".env",
    ".rss", ".atom", ".xsd", ".xsl", ".xslt",
    # Documentation & Text
    ".md", ".markdown", ".rst", ".txt", ".text", ".rtf", ".org", ".tex", ".latex",
    # Documents
    ".pdf", ".doc", ".docx", ".odt",
    # Spreadsheets
    ".csv", ".xls", ".xlsx", ".ods",
    # Scripts & Build
    ".makefile", ".mk", ".cmake", ".gradle", ".maven", ".pom", ".sbt",
    ".dockerfile", ".dockerignore", ".gitignore", ".gitattributes",
    # Other Code/Config
    ".lock", ".log", ".graphql", ".prisma", ".proto", ".thrift",
    ".tf", ".tfvars", ".hcl", ".nomad", ".consul",
    ".nginx", ".apache", ".htaccess",
    ".vimrc", ".zshrc", ".bashrc", ".profile", ".bash_profile",
    ".eslintrc", ".prettierrc", ".babelrc", ".tsconfig", ".jsconfig",
    ".requirements", ".pip", ".conda", ".yarn", ".package", ".compose"
)
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100

def chunk_text(text):
    chunks = []
    start = 0
    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])
        start = end - CHUNK_OVERLAP
    return chunks

def index_repo(repo_path: str, index_path: str):
    docs = []

    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(CODE_EXT):
                path = os.path.join(root, file)
                try:
                    with open(path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                        for chunk in chunk_text(content):
                            if chunk.strip():
                                docs.append(
                                    Document(
                                        page_content=chunk,
                                        metadata={"path": path}
                                    )
                                )
                except:
                    pass

    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    db = FAISS.from_documents(docs, embeddings)
    db.save_local(index_path)

    return len(docs)
