from datetime import date

from app.models import ApplicationRequest
from app.services import build_context


def test_reference_number_provided():
    request = ApplicationRequest(
        applicant_name="Rahim",
        application_date=date.today().isoformat(),
        reference_number="REF-001",
        items=[{"description": "Fee", "amount": 500}]
    )

    context = build_context(request.model_dump())

    assert context["reference_number"] == "REF-001"


def test_reference_number_missing():
    request = ApplicationRequest(
        applicant_name="Rahim",
        application_date=date.today().isoformat(),
        items=[{"description": "Fee", "amount": 500}]
    )

    context = build_context(request.model_dump())

    assert context["reference_number"] == ""