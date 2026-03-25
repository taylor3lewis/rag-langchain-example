from dotenv import load_dotenv
from langchain_chroma.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings

from config import VECTOR_DB_PATH, SCORE_LIMIT

load_dotenv()

question = input("Faça sua pergunta aqui: ")

db = Chroma(
    persist_directory=VECTOR_DB_PATH,
    embedding_function=OpenAIEmbeddings()
)

prompt_template = """
Responda a pergunta do usuário: "{question}",
 
com base nessas informações: {info_base}.

Caso não encontre a resposta nessas informações, diga "Não sei."
"""

results = db.similarity_search_with_relevance_scores(question, k=3)

if results[0][1] < SCORE_LIMIT:
    print("Não encontrei essa informação no texto...")
else:
    info_base = "\n\n".join([r[0].page_content for r in results])
    prompt_template = ChatPromptTemplate.from_template(prompt_template)
    prompt = prompt_template.invoke({"question": question, "info_base": info_base})

    chat = ChatOpenAI()
    answer = chat.invoke(prompt)
    print(f"Resposta: {answer.content}")
