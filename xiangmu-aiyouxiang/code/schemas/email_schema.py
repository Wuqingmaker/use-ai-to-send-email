from pydantic import BaseModel,Field

class EmailSchema(BaseModel):
    to: str = Field(...,description="收件人邮箱")
    subject: str=Field(...,description="邮箱主题")
    content: str=Field(...,description="邮箱内容")
    #定义的东西，方面后面使用