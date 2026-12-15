-- Preserve refunds as negative amounts; remove exact duplicates.
-- Run after loading the raw CSV into expense_stage.
INSERT INTO expense_transactions
    (transaction_id, txn_date, category_name, description,
     amount, payment_method)
SELECT transaction_id, TO_DATE(txn_date, 'YYYY-MM-DD'),
       NVL(category_name, 'Miscellaneous'), description,
       amount, payment_method
FROM (
    SELECT DISTINCT transaction_id, txn_date, category_name,
                    description, amount, payment_method
    FROM expense_stage
);
COMMIT;

CREATE OR REPLACE VIEW monthly_expense_summary AS
SELECT TRUNC(txn_date, 'MM') AS month_start,
       ROUND(SUM(amount), 2) AS net_expenditure,
       15000 AS monthly_budget,
       ROUND(SUM(amount) - 15000, 2) AS variance,
       CASE WHEN SUM(amount) > 15000 THEN 'Over Budget'
            ELSE 'Within Budget' END AS budget_status
FROM expense_transactions
GROUP BY TRUNC(txn_date, 'MM');

CREATE OR REPLACE VIEW category_expense_summary AS
SELECT category_name,
       ROUND(SUM(amount), 2) AS net_expenditure,
       ROUND(100 * SUM(amount) /
             NULLIF((SELECT SUM(amount)
                     FROM expense_transactions), 0), 2) AS share_pct
FROM expense_transactions
GROUP BY category_name;

-- Overall expenditure and transaction statistics.
SELECT COUNT(*) AS clean_rows,
       SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END)
           AS gross_expenditure,
       -SUM(CASE WHEN amount < 0 THEN amount ELSE 0 END)
           AS refunds,
       SUM(amount) AS net_expenditure,
       ROUND(AVG(amount), 2) AS mean_amount,
       ROUND(MEDIAN(amount), 2) AS median_amount,
       ROUND(STDDEV_POP(amount), 2) AS std_dev
FROM expense_transactions;

-- Monthly budget and category reports.
SELECT * FROM monthly_expense_summary ORDER BY month_start;
SELECT * FROM category_expense_summary ORDER BY net_expenditure DESC;

-- Verify raw and cleaned record counts.
SELECT COUNT(*) AS raw_rows FROM expense_stage;
SELECT COUNT(*) AS clean_rows FROM expense_transactions;
SELECT COUNT(*) AS missing_categories FROM expense_stage
WHERE category_name IS NULL;
SELECT COUNT(*) AS refund_transactions FROM expense_transactions
WHERE amount < 0;
