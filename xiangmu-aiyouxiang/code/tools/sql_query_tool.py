from langchain_core.tools import tool
import os
from dotenv import load_dotenv
import pymysql

from schemas.sql_schema import MYSQLchema

load_dotenv()

@tool("sql_query", args_schema=MYSQLchema)
def sql_query(sql: str) -> str:
    """
    执行MySQL查询语句，仅用于SELECT查询数据库数据
    Args:
        sql: 合法的MySQL SELECT查询语句
    """
    conn = None
    cursor = None
    try:
        conn = pymysql.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            port=int(os.getenv("MYSQL_PORT")),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE"),
            charset="utf8mb4"
        )
        cursor = conn.cursor()
        cursor.execute(sql)
        results = cursor.fetchall()
        return f"查询结果：{results}"

    except Exception as e:
        return f"数据库查询失败:{e}"
    finally:
        # 强制关闭连接，释放资源
        if cursor:
            cursor.close()
        if conn:
            conn.close()

if __name__ == "__main__":
    res = sql_query.invoke({"sql": "select * from user;"})
    print(res)
    #这是在看你的数据库里加了哪些人


