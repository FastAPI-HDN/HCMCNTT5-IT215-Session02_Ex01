from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/getStudents")
def get_students():
    return  students