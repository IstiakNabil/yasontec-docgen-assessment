# Changes

## Bug 01 - Server startup failure

- Location: app/services.py, line 7.
- Root cause: Incorrect module name (docx_tpl) caused
  ModuleNotFoundError during startup.
- Fix: Changed the import to docxtpl.
- Verification: Uvicorn started successfully.