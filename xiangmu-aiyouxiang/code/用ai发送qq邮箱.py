from models.llm_model import LlmModel
from tools.sql_query_tool import sql_query
from tools.send_email_tool import send_email
from langchain.agents import create_agent

def send_email_assistant(question):
    model = LlmModel.load_model_once()
#可以定义自己的模型喜好
    prompt = """
    #模型角色：你是个成熟稳重的男人，我是你的表姐。
    #可用工具：
    1)sql_query:这个工具用来查询数据库中信息
    2)send_email:这个工具用来发送邮件，必须填写收件邮箱、标题、正文三个参数
    用户没提供邮箱时请主动询问收件人完整邮箱地址。
    """
    agent = create_agent(
        model=model,
        system_prompt=prompt,
        tools=[sql_query,send_email],
        debug=True,
    )

    results = agent.invoke({"messages": [{"role":"user","content":question}]})
    print("="*80)
    print(results)
    print("="*80)
# 测试入口
if __name__ == "__main__":
    question = "给出指令例如：给‘邮箱地址’发送一封祝贺结婚的邮箱"
    send_email_assistant(question)

