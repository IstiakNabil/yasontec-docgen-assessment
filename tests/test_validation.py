import pytest
from datetime import date, timedelta
from pydantic import ValidationError
from app.models import ApplicationRequest

def valid_data():
    return {
        "applicant_name": "Test Applicant",
        "application_date": date.today().isoformat(),
        "items": [
            {"description": "Fee", "amount": 500}
        ]
    }

def test_empty_items():
    data = valid_data()
    data["items"] = []

    with pytest.raises(ValidationError):
        ApplicationRequest(**data)

@pytest.mark.parametrize("amount", [0, -500])
def test_invalid_amount(amount):
    data = valid_data()
    data["items"][0]["amount"] = amount

    with pytest.raises(ValidationError):
        ApplicationRequest(**data)


@pytest.mark.parametrize("invalid_date", [
    "hello",
    "2026-02-30",
    "2026-1-3",
    "03/12/2026"
])
def test_invalid_date(invalid_date):
    data = valid_data()
    data["application_date"] = invalid_date

    with pytest.raises(ValidationError):
        ApplicationRequest(**data)

def test_future_date():
    data = valid_data()
    tomorrow = date.today() + timedelta(days=1)
    data["application_date"] = tomorrow.isoformat()

    with pytest.raises(ValidationError):
        ApplicationRequest(**data)

def test_valid_request():
    request = ApplicationRequest(**valid_data())
    assert request.items[0].amount == 500