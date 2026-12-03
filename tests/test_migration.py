import shutil
import sqlite3
from pathlib import Path

from app import db


def test_legacy_database_migration(tmp_path):
    legacy_path = Path("sample_data/legacy_documents.db")
    db_file = tmp_path / "migration.db"

    shutil.copy2(legacy_path, db_file)

    with sqlite3.connect(db_file) as conn:
        before = conn.execute(
            "SELECT * FROM documents ORDER BY id"
        ).fetchall()

    db.init_db(db_file)
    db.init_db(db_file)

    with sqlite3.connect(db_file) as conn:
        after = conn.execute(
            "SELECT * FROM documents ORDER BY id"
        ).fetchall()

    assert len(before) == len(after)

    for old, new in zip(before, after):
        assert old == new[:5]
        assert new[5] == old[4][:10]