from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(model="models/gemini-flash-latest")

prompt = PromptTemplate(
    template='Write a summary for the following poem \n{poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

loader = TextLoader('cricket.txt',encoding='utf-8')

chain =  prompt | llm | parser

docs = loader.load()

# print(len(docs))
# print(docs[0])
# print(docs[0].page_content)
# print(docs[0].metadata)



chain =  prompt | llm | parser

result = chain.invoke({'poem':docs[0].page_content})

print(result)