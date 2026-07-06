from fastapi import FastAPI, Depends
from pydantic import BaseModel
from database import get_db 
from sqlalchemy.orm import Session
from shipment_services import create_shipments_services, get_all_shipments


app = FastAPI()

class CreateShipments(BaseModel):
    tracking_number: str
    

@app.post('/shipments')
def create_shipments(new_shipments: CreateShipments, db: Session = Depends(get_db)):
    new = create_shipments_services(db, new_shipments.tracking_number)
    return {
        'message': 'Success',
        'data': new
    }
    
@app.get('/shipments')
def get_shipments(db: Session = Depends(get_db)):
    return get_all_shipments(db)

