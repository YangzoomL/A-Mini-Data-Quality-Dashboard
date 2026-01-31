from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
import pytz
from .database import Base

class Dataset(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    filename = Column(String, nullable=False)
    report = Column(Text, nullable=False)  # Store the data quality report as a JSON string
