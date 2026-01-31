import json
from sqlalchemy.orm import Session
from models import Dataset

def create_dataset(db: Session, name: str, filename: str, report: dict):
    dataset = Dataset(
        name=name,
        filename=filename,
        report=json.dumps(report),
    )
    db.add(dataset)
    db.commit()
    db.refresh(dataset)
    return dataset

def get_datasets(db: Session):
    return db.query(Dataset).all()

def get_dataset(db: Session, dataset_id: int):
    return db.query(Dataset).filter(Dataset.id == dataset_id).first()