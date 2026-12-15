SET SERVEROUTPUT ON

CREATE OR REPLACE PROCEDURE check_monthly_budget (
    p_month IN DATE
) AS
    v_spend NUMBER(12,2);
    v_budget CONSTANT NUMBER := 15000;
BEGIN
    SELECT NVL(SUM(amount), 0)
    INTO v_spend
    FROM expense_transactions
    WHERE txn_date >= TRUNC(p_month, 'MM')
      AND txn_date < ADD_MONTHS(TRUNC(p_month, 'MM'), 1);

    DBMS_OUTPUT.PUT_LINE(TO_CHAR(p_month, 'Mon YYYY')
        || ': expenditure = ' || TO_CHAR(v_spend, 'FM999990.00'));
    IF v_spend > v_budget THEN
        DBMS_OUTPUT.PUT_LINE('Over Budget by '
            || TO_CHAR(v_spend - v_budget, 'FM999990.00'));
    ELSE
        DBMS_OUTPUT.PUT_LINE('Within Budget');
    END IF;
END;
/

BEGIN
    check_monthly_budget(DATE '2026-03-01');
    check_monthly_budget(DATE '2026-05-01');
    check_monthly_budget(DATE '2026-06-01');
END;
/
