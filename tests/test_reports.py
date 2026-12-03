from app import db


def test_monthly_report(tmp_path):
    db_file = tmp_path / "report.db"
    db.init_db(db_file)

    db.save_document(
        "First", "a.docx", 100,
        db_path=db_file,
        application_date="2026-11-01"
    )

    db.save_document(
        "Second", "b.docx", 200.50,
        db_path=db_file,
        application_date="2026-11-15"
    )

    db.save_document(
        "Third", "c.docx", 500,
        db_path=db_file,
        application_date="2026-12-01"
    )

    db.save_document(
        "Fourth", "d.docx", 900,
        db_path=db_file,
        application_date="2025-11-01"
    )

    report = db.monthly_report(2026, db_path=db_file)

    assert report == [
        {
            "month": "2026-11",
            "document_count": 2,
            "total_amount": 300.50
        },
        {
            "month": "2026-12",
            "document_count": 1,
            "total_amount": 500.0
        }
    ]