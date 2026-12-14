from fastapi import FastAPI, Path

import json

app = FastAPI()


def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data

        
@app.get("/")
def hello():
    return {'message':'Patient Management System API'}

@app.get('/about')
def about():
    return {'message': 'A fully functional API to manage your patient records'}

@app.get('/patient')
def view():
    data = load_data()
    return data


@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description="ID of the patient in the Db  Example ", example="P001")): # is path parameter to use the patient_id to retrieve the patient record
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    return {'error': 'Patient not found'}