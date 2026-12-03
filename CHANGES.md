# Changes

## Bug 01 - Server startup failure

- Location: app/services.py, line 7.
- Root cause: Incorrect module name (docx_tpl) caused
  ModuleNotFoundError during startup.
- Fix: Changed the import to docxtpl.
- Verification: Uvicorn started successfully.

## Bug 02 - Incorrect total calculation

- Location: app/utils.py, calculate_total().
- Root cause: The loop used range(len(items) - 1),
  excluding the last item from the calculation.
- Fix: Changed the loop to range(len(items)) to
  include every item.
- Verification: test_calculate_total_includes_every_item passes.

## Bug 03 - Financial precision

- Location: app/utils.py, calculate_total().
- Root cause: Floating-point arithmetic introduced
  precision errors during monetary calculations.
- Fix: Used Decimal for summation and converted the
  final result to float for backward compatibility.
- Verification: Both total calculation tests pass.

## Bug 04 - Missing decimal places

- Location: app/utils.py, format_amount().
- Root cause: Integer conversion removed the fractional
  portion of monetary amounts.
- Fix: Used the ,.2f format specifier to display
  thousands separators and two decimal places.
- Verification: Amount formatting test passes.

## Bug 05 - Incorrect date formatting

- Location: app/utils.py, format_date().
- Root cause: Used %M (minutes) instead of %m (month).
- Fix: Corrected the date format to %d/%m/%Y.
- Verification: Date formatting test passes.

## Bug 06 - Optional address crash

- Location: app/services.py, build_context().
- Root cause: Called strip() on an optional address
  that could contain None.
- Fix: Used data.get("address") with an empty string
  fallback before calling strip().
- Verification: Optional address test passes.

## Bug 07 - Cross-request applicant data leakage

- Location: app/services.py, build_context().
- Root cause: A mutable dictionary used as a default
  argument was shared across multiple function calls.
  Previous applicant remarks could remain in the context.
- Fix: Changed the default argument to None and created
  a fresh dictionary for each normal request.
- Verification: Applicant isolation test passes.

## Bug 08 - Filename collision

- Location: app/utils.py, safe_filename().
- Root cause: ASCII-only sanitization removed Bangla
  characters, producing identical empty filenames.
- Fix: Added a fallback filename and UUID-based
  uniqueness to prevent document overwriting.
- Verification: Both filename tests pass.

## Bug 09 - Swapped database fields

- Location: app/db.py, save_document().
- Root cause: The applicant_name and file_path values
  were supplied in reverse order to the SQL statement.
- Fix: Corrected the parameter order to match the
  database columns.
- Verification: Both existing database tests pass.

## Bug 10 - SQL injection vulnerability

- Location: app/db.py, search_documents().
- Root cause: User input was directly interpolated
  into the SQL query, creating a security vulnerability
  and breaking searches containing apostrophes.
- Fix: Replaced string interpolation with a parameterized
  SQL query.
- Regression test: Added test_db_security.py to verify
  correct searching of names containing apostrophes.
- Verification: All database tests pass.