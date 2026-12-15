# Oracle SQL extension
Scripts designed for Oracle Database and SQL*Loader. An Oracle instance was not
available to execute these scripts; expected results were reconciled from the
provided CSV using independent Python calculations.

Run 01_schema.sql in a fresh schema (SQL*Plus/SQLcl/SQL Developer).
From the project root, run SQL*Loader with control=sql/02_load.ctl and your own
Oracle connection; enter credentials securely when prompted.
Run 03_clean_and_views.sql, then 04_budget_check.sql. Do not repeat the APPEND
load without clearing staging and target tables or recreating the project schema.

Expected: raw 150, cleaned 146, missing categories 5, refunds 5, net 81708.17.
March and May exceed the 15000 monthly budget; June is within budget.
