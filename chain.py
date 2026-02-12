from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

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

# chain invocation
# chain = prompt_template | llm | str_parser
chain = RunnableSequence(prompt_template, llm, str_parser)
response = chain.invoke({"input": "what is the capital of US?"})
print(response)
