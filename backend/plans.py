from pydantic import BaseModel, ConfigDict
from datetime import datetime

class DataOut(BaseModel):
    id: int
    name: str
    
    model_config = ConfigDict(from_attributes=True)