from typing import List, Optional
from pydantic import BaseModel, Field, field_validator
from datetime import date
import re

class Item(BaseModel):
    description: str
    amount: float = Field(gt=0, allow_inf_nan=False)


class ApplicationRequest(BaseModel):
    applicant_name: str
    address: Optional[str] = None
    application_date: str  # ISO format: YYYY-MM-DD
    is_priority: bool = False
    remarks: Optional[str] = None
    items: List[Item] = Field(min_length=1)
    currency: str = "BDT"
    reference_number: Optional[str] = None
    @field_validator("application_date")
    @classmethod
    def validate_application_date(cls, value):
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
            raise ValueError("Date must be in YYYY-MM-DD format")

        try:
            application_date = date.fromisoformat(value)
        except ValueError:
            raise ValueError("Application date must be a valid date")

        if application_date > date.today():
            raise ValueError("Application date cannot be in the future")

        return value