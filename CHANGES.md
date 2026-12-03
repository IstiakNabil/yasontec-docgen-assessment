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