from fastapi import FastAPI
from pydantic import BaseModel,HttpUrl
import psycopg2
from psycopg2.extras import RealDictCursor
import time

class Course(BaseModel):
    name: str
    duration: float
    website: HttpUrl
while True:
    try:
        conn=psycopg2.connect(host='localhost', database="olit mass" , user="postgres" , password='1234',cursor_factory=RealDictCursor)
        cursor=conn.cursor()
        print("okh")
        break
    except Exception as e:
        print("no")
        print(e)
        time.sleep(2)

app =FastAPI()
@app.get("/")
def get_root():
    cursor.execute(""" SELECT * FROM mass """)
    data=cursor.fetchall()
    return {"Data":data}
    return {"message": "i am a learing fastapi"}
@app.post("/post")
def post_root(post: Course):
    return {"data": post}

