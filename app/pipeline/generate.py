import os;
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature=0, api_key=os.getenv("GEMINI_API_KEY"))

prompt = ChatPromptTemplate([
    ("system", "You are a helpful assistant or AI bot that can answer questions based on the context provided. Answer the question based only on the following context. If you cannot answer from the context, say 'I don't have information about that.'"),
    ("human","Some context from the documents: {context}\n\nSource url: {url}\n\nQuestion: {question}")
])

# Chain with memory
chain = prompt | model

def generate_response(context, question,url):

    # Get response
    response = chain.invoke({"context": context, "question": question,"url":url})
    
    # Save to memory
    # memory.save_context({"input": user_input}, {"output": response.content})
    
    return response.content