# E-commerce Sales Dashboard (Power BI)
**INLIGHN TECH Data Science Internship — Sidhant Kumar**

## Open the project
1. Extract the ZIP to a local folder. Do not separate the .pbip file from the .Report and .SemanticModel folders.
2. Use a recent version of Microsoft Power BI Desktop for Windows. If your version requires it, enable Power BI Project (.pbip) and enhanced report format (PBIR) under File > Options and settings > Options > Preview features, then restart Desktop.
3. Double-click `Ecommerce_Sales_Dashboard.pbip` or open it using File > Open in Power BI Desktop.
4. Choose Home > Refresh if the report initially has no data. The model embeds the contents of the supplied CSVs, so the queries do not require absolute paths.
5. Select any Quarter, State or Category slicer; inspect the cards and charts. Clear selections to return to all 2018 data.
6. On the State chart, use the drill controls to navigate from State to City. On the Profit chart, use drill up/down to move between Category and Sub-Category.
7. Select File > Save As and choose Power BI Desktop file (.pbix) if your submission portal requires that format. Review the actual report in Desktop first.

**Important:** Power BI Desktop is not available in the preparation environment. The PBIP report JSON files passed public Microsoft schema validation and the source data was independently reconciled, but opening, refreshing, drill controls and slicer behavior must be verified in Desktop. The PDF is an independently rendered, all-data preview, not a Power BI Desktop export. It shows top 10 states and top 8 customers for readability; the interactive report includes all categories.

## Folder contents
- Ecommerce_Sales_Dashboard.pbip — editable project entry point
- Ecommerce_Sales_Dashboard.Report — report page and visual definitions
- Ecommerce_Sales_Dashboard.SemanticModel — embedded source data and measures
- Orders.csv and Details.csv — original datasets
- Instructions.pdf — original internship project instructions
- Dashboard_Preview.pdf — static preview
- PowerBI_Manual_Steps.md — alternative steps to build or repair the dashboard in Desktop

## Data model
Orders (one row per Order ID) → Details (many rows per Order ID).
The active relationship is Orders[Order ID] (1) to Details[Order ID] (*), with a single filtering direction from Orders to Details.

## Validated totals (all quarters)
- Sales = 437,771
- Quantity = 5,615
- Profit = 36,963
- Orders = 500
- Average order value = 875.54
- Order line count = 1,500

The source covers Jan-Dec 2018. Currency is not specified in the source, so sales and profits are displayed without a currency symbol.

## Simple interpretation
Maharashtra has the highest sales (102,498). Q1 has the highest sales (161,288) and profit (25,942). Q3 records a net loss (-1,469), a useful starting point for further analysis. These results describe the supplied historical dataset.

Power BI project format documentation:
https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset
https://learn.microsoft.com/en-us/power-bi/developer/embedded/projects-enhanced-report-format
