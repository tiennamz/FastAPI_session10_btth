from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models import ShipmentModel


def create_shipments_services(db: Session, tracking_number: str):
    existed_tracking_number = db.query(ShipmentModel).filter(ShipmentModel.tracking_number == tracking_number).first()
    
    if existed_tracking_number: 
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Mã vận đơn này đã được khởi tạo trước đó'
        )
        
    new_shipment = ShipmentModel(
        tracking_number=tracking_number
    )    
    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)
    return new_shipment


def get_all_shipments(db: Session):
    list_shipments = db.query(ShipmentModel).all()
    return list_shipments