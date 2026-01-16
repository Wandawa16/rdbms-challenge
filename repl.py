from core.database import Database
from sql.parser import parse
from sql.executor import execute

db = Database()

print("Simple RDBMS. Type 'exit' to quit.")

while True:
    sql = input("db> ")
    if sql.lower() == "exit":
        break
    try:
        parsed = parse(sql)
        result = execute(db, parsed)
        print(result)
    except Exception as e:
        print("Error:", e)
