from pydantic import BaseModel,Field

class MYSQLchema(BaseModel):
    sql:str=Field(...,description="sql查询语句")
