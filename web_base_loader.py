from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(model="models/gemini-flash-latest")

prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n{text}',
    input_variables=['question','text']
)

parser = StrOutputParser()
url = 'https://www.amazon.in/Apple-2025-MacBook-Laptop-10%E2%80%91core/dp/B0FWD7KG7N/ref=sr_1_2_sspa?adgrpid=1318316934977941&dib=eyJ2IjoiMSJ9.enM5fz-y42CUJ4Q43xaoKOPJjhgOBjHLE77yh9aKHv86C4M2_CIwb38ceLQJLqDe_9c33gQS0S9yWbE1-7_2KRRyljcgXOdQdkvqk9QlEMT8oJt8R8KPvjCxl4bCVxJh9wctBXS5OCrUofhada6-eUODQnAnebSYTY_EypJe3m788iqA3pbG2bDewPIhx7aEO5W0HNZPi2ibDt0LX1XGjkziQPQgBbm-7pp587ysnGE.nmuLI2gD3U4fWsgL5fEZmNb5jX335OWa0ij2IsAJHrg&dib_tag=se&hvadid=82395043482443&hvbmt=bp&hvdev=c&hvlocphy=148595&hvnetw=o&hvqmt=p&hvtargid=kwd-82396122580458%3Aloc-90&hydadcr=26920_2800306&keywords=apple+laptop+computers&mcid=ca5d102a936832d2adaf286b6ca4bf81&qid=1764844112&sr=8-2-spons&aref=ixd3LEVk9Y&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1'

loader = WebBaseLoader(url)

docs = loader.load()

# print(len(docs))
# print(docs[0].page_content)

chain = prompt | llm | parser

result = chain.invoke({'question':'What is the price of the macbook?','text':docs[0].page_content})

print(result)
