from langchain_core.tools import tool
import smtplib
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv
from schemas.email_schema import EmailSchema
load_dotenv()
@tool("send_email",args_schema=EmailSchema)
def send_email(to:str,subject:str,content:str)->str:
    """
    发送邮件
    """
    try:
        msg = MIMEText(content)
        msg["to"] = to
        msg["from"] = os.getenv("EMAIL_FROM")
        msg["subject"] = subject
        smtp=smtplib.SMTP_SSL(os.getenv("EMAIL_HOST"),port=465)
        smtp.login(os.getenv("EMAIL_FROM"), os.getenv("EMAIL_PASSWORD"))
        smtp.sendmail(os.getenv("EMAIL_FROM"), to, msg.as_string())
        smtp.quit()
        print("成功发送.")
        return "success"
    except Exception as e:
        print(f"失败:{e}")
        return f"失败:{e}"

if __name__=="__main__":
    send_email.invoke({"to":"430073351@qq.com","subject":"111","content":"222"})

    #这是个测试，看能不能正常发送邮箱