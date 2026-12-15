# Power BI Desktop – dashboard implementation guide
A native .pbix file has not been created or tested. In Power BI Desktop on Windows:
1. Import outputs/cleaned_expenses.csv using Get Data > Text/CSV.
2. Rename the table Expenses; set Date to Date, Amount to Decimal Number,
   Month and Month_Label to Text. Sort Month_Label by Month.
3. Create these DAX measures (negative refunds reduce net spending):

Net Expenditure = SUM(Expenses[Amount])
Gross Expenditure = CALCULATE(SUM(Expenses[Amount]), Expenses[Amount] > 0)
Refunds = -CALCULATE(SUM(Expenses[Amount]), Expenses[Amount] < 0)
Transactions = COUNTROWS(Expenses)
Monthly Budget = 15000
Budget For Selection = [Monthly Budget] * DISTINCTCOUNT(Expenses[Month])
Budget Variance = [Net Expenditure] - [Budget For Selection]

4. KPI cards: net, gross, refunds, transactions, budget variance.
5. Donut: Category and Net Expenditure. Clustered column chart:
   Month_Label, Net Expenditure, Monthly Budget. Line chart: Month_Label and Net
   Expenditure. Slicers: Month_Label, Category, Payment_Method.
6. For overall budget adherence, use the monthly chart without category/payment
   filters; category-only spending is not an overall budget check.
7. Verify the unfiltered net total 81708.17, 146 transactions, and March/May over
   budget. Save as Personal_Expense_Budget.pbix.
