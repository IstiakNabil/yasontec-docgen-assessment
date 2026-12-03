from app import db


def test_search_name_with_apostrophe(tmp_path):
    db_file = tmp_path / "test.db"
    db.init_db(db_file)

    db.save_document(
        "John O'Brien",
        "output/john.docx",
        500,
        db_path=db_file
    )

    results = db.search_documents(
        "O'Brien",
        db_path=db_file
    )

    assert len(results) == 1
    assert results[0]["applicant_name"] == "John O'Brien"