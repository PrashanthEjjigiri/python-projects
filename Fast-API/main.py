from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

con= sqlite3.connect("Students.db")

cur=con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER
)
""")

con.commit()
con.close()

class Student(BaseModel):
    name: str
    age:int
    
@app.post("/createStudent")
def createStudent(student: Student):
    con= sqlite3.connect("Students.db")
    cur=con.cursor()
    cur.execute("INSERT INTO students (name, age) VALUES (?, ?)",
        (student.name, student.age))
    con.commit()
    stu_id=cur.lastrowid
    con.close()
    return {"id" : stu_id,
            "Name": student.name,
            "Age" : student.age
        }