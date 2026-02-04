from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


loader = PyPDFLoader('RAG/Document_loaders/dl-curriculum.pdf')
doc = loader.load()

text_splitter = CharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 20,
    separator=''
)

result = text_splitter.split_documents(doc)

print(result[1].page_content)