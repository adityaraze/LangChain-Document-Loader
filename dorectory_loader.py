from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader

loader = DirectoryLoader(
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

# docs = loader.load()
docs = loader.lazy_load() #load one document at a time

# print(len(docs))

# print(docs[45].page_content)
# print(docs[45].metadata)

for document in docs:
    print(document.metadata)


