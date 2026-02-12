from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

load_dotenv()

# task1-[prompt]
prompt_template = ChatPromptTemplate.from_messages({
    ("system", "you are a helpful assistant"),
    ("human", "{input}")
})

# task2 - [LLM]
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

# task3 - [str parser]
str_parser = StrOutputParser()


# task4 - [Custom runnable]
def dictionary_maker(text: str) -> dict:
    return {"text": text}


dictionary_maker_runnable = RunnableLambda(dictionary_maker)

# task5 [Template for Post]
prompt_post = ChatPromptTemplate.from_messages({
    ("system", "you are a social media post generator"),
    ("human", "Create a post for the folowing LinkedIn: {text}")
})

# chain invocation
chain = (
        prompt_template
        | llm
        | str_parser
        | dictionary_maker_runnable
        | prompt_post
        | llm
        | str_parser
    )
response = chain.invoke({"input": "what is the capital of India?"})
print(response)
