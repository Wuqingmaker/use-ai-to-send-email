from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
import threading


load_dotenv()

class LlmModel:
    _model = None
    _lock = threading.Lock()
    @classmethod
    def load_model_once(cls):
        if cls._model is None:
            with cls._lock:
                cls._model=ChatOpenAI(
                    model_name=os.getenv("MODEL_NAME"),
                    api_key=os.getenv("MODEL_API_KEY"),
                    base_url=os.getenv("MODEL_BASE_URL"),
                    streaming=True,
                )
        return cls._model

if __name__ == "__main__":
    model = LlmModel.load_model_once()
    results=model.invoke(input="你是谁")
    print(results)
    print("="+80)
    print(results.content)

    #这是看模型能不能用
