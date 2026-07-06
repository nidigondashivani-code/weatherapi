from fastapi import FastAPI
from database import SessionLocal, engine
from models import Task,Base,User
import requests
from dotenv import load_dotenv
import os
app=FastAPI()
load_dotenv()

@app.get("/")
def home():
    return "Api is running"

@app.get("/get_task")
def home():
    try:
        db=SessionLocal()
        task=db.query(Task).all()
        return task
    except Exception as e:
        return {"error":str(e)}
    finally:
        db.close()
@app.post('/get-weather/{city}')
def get_weather(city:str):
    try:
        response=requests.get
        (f"http://api.weatherapi.com/v1/current.json?key={os.getenv('WEATHER_API')}&q={city}")
        data=response.json()
        return data['current']['temp_c']
    except Exception as e:
        return {"error":str(e)}
@app.post('/add-task')
def add_task(data:dict):
    task_title=data['title']
    try:
        db=SessionLocal()
        task=Task(title=task_title)
        db.add(task)
        db.commit()
        return task
    except Exception as e:
        return {"Error":str(e)}
    finally:
        db.close()
@app.delete('/delete/{task_id}')
def delete_task(task_id:int):
    db=SessionLocal()
    record=db.query(Task).filter(Task.task_id==task_id).first()
    if not record:
        return f"No task found with id {task_id}"
    
    db.delete(record)
    db.commit()
    return f"Task deleted successfully"
@app.put('/update/{task_id}')
def update_task(task_id:int,data:dict):
    db=None
    try:

        db=SessionLocal()
        record=db.query(Task).filter(Task.task_id==task_id).first()
        if not record:
            return f"No task found with id {task_id}"
        record.title=new_task_title
        record.staus=new_task_status
        db.commit()
        db.refresh(record)
        return record
    except Exception as e:
        return str(e)
    finally:
        if db is not None:
            db.close()