# Build or repair the project manually in Power BI Desktop

Use these steps only if you need to recreate the report or explain the project.

## 1. Import and prepare
- Home > Get Data > Text/CSV, import Orders.csv and Details.csv separately.
- Transform Data. Confirm Order ID is Text in both tables.
- Orders: Order Date must be Date (use Change Type > Using Locale > English (United Kingdom) for day-month-year).
- Details: Amount, Profit and Quantity are Whole Number. Category, Sub-Category and PaymentMode are Text.
- Check both tables for null values and verify Orders has unique Order IDs.
- Close & Apply.
- Model view: create one-to-many active relationship Orders[Order ID] (1) to Details[Order ID] (*), single cross-filter direction.

## 2. Create date columns
In Orders, use New Column:

```dax
Month = FORMAT(Orders[Order Date], "MMM")
Month Number = MONTH(Orders[Order Date])
Quarter = "Q" & QUARTER(Orders[Order Date])
```

Select Month > Column tools > Sort by column > Month Number.

## 3. Create DAX measures
Create these measures in Details:

```dax
Total Sales = SUM(Details[Amount])
Quantity Sold = SUM(Details[Quantity])
Total Profit = SUM(Details[Profit])
Order Count = DISTINCTCOUNT(Details[Order ID])
Average Order Value = DIVIDE([Total Sales], [Order Count], 0)
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
```

Format AOV to 2 decimals; Profit Margin as percentage.

AOV is total sales divided by distinct order IDs, NOT average line-item sales.

## 4. Create the visuals
| Visual | Axis / Legend / Field | Value |
|---|---|---|
| Card | — | Total Sales |
| Card | — | Quantity Sold |
| Card | — | Total Profit |
| Card | — | Average Order Value |
| Clustered column chart | Orders[Month] | Total Profit |
| Clustered bar chart | Orders[State], then Orders[City] | Total Sales |
| Donut chart | Details[Category] | Quantity Sold |
| Donut chart | Details[PaymentMode] | Quantity Sold |
| Stacked column chart | Orders[CustomerName]; legend Details[Category] | Total Sales |
| Clustered bar chart | Details[Category], then Details[Sub-Category] | Total Profit |

Add Orders[Quarter], Orders[State] and Details[Category] as separate dropdown slicers.
For drill-down, put the two fields in the Axis well in the listed order; use the drill icons on each chart. Expand the Category hierarchy to show Sub-Category profit.
Use total sales, total profit, order count and quantity where appropriate in the Tooltip field wells. Sort state/customer charts by total sales descending, sub-category by total profit, and month by Month Number ascending.

Set canvas background to soft blue (#EAF2F8). Use a white visual background and a dark navy title. Arrange 4 cards above 6 charts.

## 5. Validate and save
With filters cleared, validate 437,771 sales, 5,615 quantity, 36,963 profit, 500 orders, AOV 875.54.
Select Q1: sales 161,288; quantity 2,008; profit 25,942; 173 orders. Clear selection. Test state and category filters and the drill-down chart controls in Desktop.
Save As a .pbix file for submitting, or retain the complete project folder in a ZIP.
