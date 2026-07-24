# Inventory Health Dashboard

## Project Overview

The Inventory Health Dashboard is a Python-based ETL (Extract, Transform, Load) project that automates the preparation and analysis of inventory data. The project reads raw inventory records from Excel, inspects the quality of the data, cleans inconsistencies, performs business analysis, and exports the results into a structured Excel report.

The project was built to simulate the workflow followed in a real business environment, where raw data is rarely ready for analysis and must first be validated and standardized before reliable business insights can be generated.

---

# Project Objectives

The objectives of this project were to:

* Load inventory data from an Excel workbook.
* Inspect the dataset for quality issues.
* Clean inconsistent and incomplete records.
* Generate useful inventory insights.
* Export a professional Excel report containing the analysis.

---

# Dataset

The project uses an inventory dataset containing the following fields:

| Column        | Description                 |
| ------------- | --------------------------- |
| Product       | Product name                |
| Category      | Product category            |
| Supplier      | Product supplier            |
| Cost          | Cost per unit               |
| Selling Price | Selling price per unit      |
| Stock         | Quantity currently in stock |

---

# Project Structure

```text
Inventory Health Dashboard
│
├── data/
│   └── inventory.xlsx
│
├── output/
│   └── Inventory_Report.xlsx
│
├── dataloader.py
├── inspection.py
├── clean.py
├── analysis.py
├── export.py
└── main.py
```

---

# Workflow

The project follows a simple ETL pipeline:

```text
Raw Inventory Data
        │
        ▼
Load Dataset
        │
        ▼
Inspect Data
        │
        ▼
Clean Data
        │
        ▼
Analyze Data
        │
        ▼
Export Excel Report
```

---

# Module Description

## dataloader.py

Responsible for loading the inventory dataset into a pandas DataFrame.

---

## inspection.py

The inspection module performs data quality checks before any cleaning takes place.

Inspection carried out includes:

* Displaying dataset dimensions.
* Displaying column names.
* Displaying data types.
* Identifying missing values.
* Locating rows containing missing values.
* Checking duplicate records.
* Displaying unique categories.
* Displaying unique suppliers.

The inspection stage is intentionally included because understanding the quality of the data is the first step before performing any cleaning or analysis.

---

## clean.py

The cleaning module standardizes the dataset by correcting common data quality issues.

Cleaning performed includes:

* Standardizing capitalization.
* Removing leading and trailing spaces.
* Correcting known spelling mistakes.
* Filling missing stock values.
* Restoring correct data types.

---

## analysis.py

Business analysis performed includes:

### Products per Category

Counts the number of products belonging to each category.

### Inventory Value by Category

Calculates the total inventory value for each category.

Inventory Value = Stock × Selling Price

### Top 5 Products by Profit Margin

Calculates profit margin for each product and ranks the top five products.

Profit Margin = (Selling Price − Cost) / Selling Price × 100

### Supplier Rankings

Ranks suppliers according to the number of products they supply.

---

## export.py

Generates an Excel workbook containing the analysis results.

The exported workbook contains separate worksheets for:

* Products per Category
* Category Value
* Top Profit Margin
* Supplier Rankings

---

## main.py

Acts as the controller of the project.

It coordinates the execution of every module in the correct order.

```text
Load
↓
Inspect
↓
Clean
↓
Analyze
↓
Export
```

Keeping `main.py` as the controller allows each module to focus on a single responsibility while maintaining a clear project flow.

---

# Output

Running the project produces an Excel report containing multiple worksheets with the generated analysis.

---

# Technologies Used

* Python
* pandas
* openpyxl
* Visual Studio Code

---

# Key Lessons Learned

This project reinforced several important data analysis and software engineering concepts.

* Most analytical work begins with understanding the quality of the data rather than producing charts.
* Inspection is a critical stage because it reveals inconsistencies that influence later decisions.
* Cleaning should always precede analysis.
* Keeping modules focused on a single responsibility makes projects easier to understand, test, and maintain.
* The order of execution matters because each stage depends on the output of the previous stage.
* Returning values from functions instead of printing them directly improves code reuse for reporting and exporting.

---

# Future Improvements

Possible future enhancements include:

* Interactive Power BI dashboard connected to the exported report.
* Automated data validation rules.
* Configuration files for reusable column mappings.
* Scheduled execution for recurring inventory reports.

---

# How to Run

1. Install the required libraries.

```bash
pip install pandas openpyxl
```

2. Place the inventory dataset inside the `data` folder.

3. Run the project.

```bash
python main.py
```

4. Open the generated report inside the `output` folder.

---

# Conclusion

The Inventory Health Dashboard demonstrates a complete data preparation workflow from raw data to business-ready reporting. Rather than focusing only on analysis, the project emphasizes the importance of inspection, cleaning, structured program design, and automation in producing reliable business insights.
