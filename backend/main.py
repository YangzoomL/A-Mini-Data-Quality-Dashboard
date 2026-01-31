from fastapi import FastAPI, UploadFile, File, Form, Depends
from sqlalchemy.orm import Session
import pandas as pd
import json

from backend.database import SessionLocal, engine, Base  #connects to the other files
from backend.models import Dataset
from backend.plans  import DataOut
from backend.report import analyze_csv

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini Data Quality Dashboard")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#upload dataset and generate report
@app.post("/data_quality")
async def upload_dataset(
    name: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    df = pd.read_csv(file.file)
    report = analyze_csv(df)

    dataset = Dataset(name=name,  filename=file.filename, report=json.dumps(report))
    db.add(dataset)
    db.commit()
    db.refresh(dataset)

    return {"id": dataset.id, "name": dataset.name}

@app.get("/data_quality", response_model=list[DataOut])
def list_datasets(db: Session = Depends(get_db)):
    return db.query(Dataset).all()

@app.get("/data_quality/{dataset_id}")
def get_dataset_report(dataset_id: int, db: Session = Depends(get_db)):
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        return {"error": "Dataset not found"}

    return json.loads(dataset.report)

from fastapi.responses import RedirectResponse

@app.get("/")
def root():
    return RedirectResponse(url="/docs")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
