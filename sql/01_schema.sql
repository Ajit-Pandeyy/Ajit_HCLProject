-- Oracle SQL: run once in an empty project schema.
CREATE TABLE expense_stage (
    transaction_id VARCHAR2(12),
    txn_date       VARCHAR2(10),
    category_name  VARCHAR2(30),
    description    VARCHAR2(120),
    amount         NUMBER(12,2),
    payment_method VARCHAR2(30)
);

CREATE TABLE expense_categories (
    category_name VARCHAR2(30) PRIMARY KEY
);

INSERT ALL
  INTO expense_categories VALUES ('Food')
  INTO expense_categories VALUES ('Transport')
  INTO expense_categories VALUES ('Shopping')
  INTO expense_categories VALUES ('Education')
  INTO expense_categories VALUES ('Entertainment')
  INTO expense_categories VALUES ('Bills')
  INTO expense_categories VALUES ('Miscellaneous')
SELECT 1 FROM dual;

CREATE TABLE expense_transactions (
    transaction_id VARCHAR2(12) PRIMARY KEY,
    txn_date       DATE NOT NULL,
    category_name  VARCHAR2(30) NOT NULL,
    description    VARCHAR2(120),
    amount         NUMBER(12,2) NOT NULL,
    payment_method VARCHAR2(30),
    CONSTRAINT fk_expense_category FOREIGN KEY (category_name)
       REFERENCES expense_categories(category_name)
);

COMMIT;
