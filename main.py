from fastapi import FastAPI, HTTPException, Path, Query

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

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description="Sort on the height,weight nad bmi "), order: str = Query('asc', description="Order of sorting", example="asc")):
    valid_fields= ['height','weight','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail= f'Invalid  field selected from {valid_fields}')
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400, detail= f'Invalid order selected from ["asc","desc"]')
    data = load_data()
    sort_order= True if order=='desc' else False 
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)
    return sorted_data 
