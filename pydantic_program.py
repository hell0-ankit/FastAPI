from pydantic import BaseModel
class Patient(BaseModel):
    name: str
    age: int
    weigth: float

def insert_patient_data(patient: Patient):
    print(f"Name: {patient.name}")
    print(f"Age: {patient.age}")
    print(f"Weight: {patient.weigth}")

patient_info = {'name': 'Ankit', 'age': 30, 'weigth': 70.5}
patient = Patient(**patient_info)
insert_patient_data(patient)