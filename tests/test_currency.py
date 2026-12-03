from app.models import ApplicationRequest
from app.services import build_context
from datetime import date


def test_default_currency():
    data = {
        "applicant_name": "Test Applicant",
        "application_date": date.today().isoformat(),
        "items": [{"description": "Fee", "amount": 500}]
    }

    request = ApplicationRequest(**data)
    context = build_context(request.model_dump())

    assert request.currency == "BDT"
    assert context["currency"] == "BDT"


def test_custom_currency():
    data = {
        "applicant_name": "Test Applicant",
        "application_date": date.today().isoformat(),
        "currency": "USD",
        "items": [{"description": "Fee", "amount": 500}]
    }

    request = ApplicationRequest(**data)
    context = build_context(request.model_dump())

    assert context["currency"] == "USD"
    assert context["total_display"] == "500.00"