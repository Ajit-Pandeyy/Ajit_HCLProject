-- Run SQL*Loader from the project root:
-- sqlldr userid=<user>@<service> control=sql/02_load.ctl
OPTIONS (SKIP=1)
LOAD DATA
INFILE 'expenses.csv'
BADFILE 'sql/expenses.bad'
APPEND
INTO TABLE expense_stage
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
  transaction_id CHAR(12),
  txn_date CHAR(10),
  category_name CHAR(30),
  description CHAR(120),
  amount DECIMAL EXTERNAL,
  payment_method CHAR(30)
)
