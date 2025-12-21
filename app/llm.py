from langchain.chat_models import ChatOpenAI
import os

llm = ChatOpenAI(
    model="openai/gpt-3.5-turbo",  # or mistralai, anthropic, etc via OpenRouter
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    openai_api_base=os.getenv("OPENAI_API_BASE"),
    temperature=0
)
