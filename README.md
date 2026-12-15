# Global Electronics Retailer
### End-to-End Data Analytics Project

## 1. Project Overview

The Global Electronics Retailer project is an end-to-end data analytics project focused on analyzing retail sales activity, customer behavior, product performance, store performance, and data quality.

The project combines Python, Pandas, PostgreSQL, SQL, Microsoft Excel, Power BI, and REST API integration to transform raw retail datasets into validated information, business insights, and interactive dashboards.

The objective is to demonstrate practical data analytics skills through data validation, database analysis, business reporting, and data visualization.

## 2. Business Objectives

- Analyze overall retail sales activity and order trends.
- Understand customer purchasing patterns.
- Identify high-performing products, brands, and categories.
- Compare physical and online store performance.
- Analyze country-wise customer and sales activity.
- Validate data quality and relationships between datasets.
- Integrate exchange-rate information using an external API.
- Develop interactive dashboards for business reporting.
- Present business findings through data storytelling.

## 3. Dataset Overview

The project uses six original source datasets.

| Dataset | Description |
|---|---|
| Customers | Customer details and demographic information |
| Products | Product names, categories, brands, costs, and prices |
| Sales | Transaction-level sales activity |
| Stores | Store details and locations |
| Exchange_Rates | Historical exchange-rate information |
| Data_Dictionary | Field definitions and dataset descriptions |

### Dataset Record Counts

| Dataset | Records |
|---|---:|
| Customers | 15,266 |
| Products | 2,517 |
| Sales | 62,884 |
| Stores | 67 |
| Exchange_Rates | 11,215 |
| Data_Dictionary | 37 |

**Data coverage:** January 1, 2016 – February 20, 2021.

Original source files are organized in `Dataset/Original/`.

### Dataset Source and Attribution

**Dataset:** Global Electronics Retailer

**Source:** Maven Analytics / Microsoft sample retail dataset (original source reference to be verified).





## 4. Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python | Data processing and validation |
| Pandas | Data profiling, cleaning, and analysis |
| PostgreSQL | Relational database storage |
| pgAdmin 4 | Database management and SQL execution |
| SQL | Business analysis and data validation |
| Microsoft Excel | Data analysis and dashboard reporting |
| Power BI | Interactive business intelligence dashboards |
| REST API | External exchange-rate data integration |
| Git | Version control |
| GitHub | Project repository and portfolio publishing |

### Python Dependencies

The project dependencies are listed in `requirements.txt`.

| Package | Purpose |
|---|---|
| pandas | Data manipulation and analysis |
| requests | API communication |
| psycopg2-binary | PostgreSQL database connectivity |

Dependencies were installed successfully using:

```bash
python -m pip install -r requirements.txt
```

## 5. Project Workflow

The project follows this analytical workflow:

1. Dataset source verification and business understanding.
2. Original dataset inspection and inventory.
3. Data profiling and missing-value analysis.
4. Data cleaning and type/format validation.
5. Duplicate-key and value-range validation.
6. Referential integrity validation.
7. Exchange-rate relationship validation.
8. PostgreSQL database loading and SQL analysis.
9. Python-based processing and API integration.
10. Excel analysis and dashboard development.
11. Power BI dashboard development.
12. Business storytelling and insight presentation.


## 6. Data Quality and Validation

The project includes the following validation activities:

- Dataset inventory audit.
- Column-level missing-value profiling.
- Missing-value investigation and classification.
- Duplicate-key validation.
- Data type and format validation.
- Value-range validation.
- Referential integrity validation.
- Exchange-rate relationship validation.
- Critical business field definition review.
- Exchange-rate value investigation.
- Delivery-date availability analysis.

### Key Data Quality Findings

| Validation / Finding | Result |
|---|---:|
| Sales records | 62,884 |
| Missing delivery dates | 49,719 |
| Missing delivery-date percentage | 79.06% |
| Missing store square-meter value | 1 |
| Duplicate keys identified | 0 |
| Sales-to-customer relationships | All matched |
| Sales-to-product relationships | All matched |
| Sales-to-store relationships | All matched |
| Sales-to-exchange-rate relationships | All matched |

Missing delivery dates were not artificially imputed. They were retained and analyzed as a data-quality limitation.

## 7. PostgreSQL and SQL Analysis

PostgreSQL 19 was used as the relational database for storing and analyzing retail datasets.

**Database Name:** `Global_Electronics_Retailer`

### Database Tables

| Table Name | Records | Description |
|---|---:|---|
| customers | 15,266 | Customer information |
| products | 2,517 | Product information |
| sales | 62,884 | Sales transaction records |
| stores | 67 | Store information |
| exchange_rates | 11,215 | Historical exchange-rate data |
| api_exchange_rates | 90 | API-integrated exchange-rate data |

### SQL Business Analysis

| No. | SQL Analysis | Purpose |
|---:|---|---|
| 1 | Table Record Counts | Verify records in database tables |
| 2 | Overall Business KPIs | Calculate sales records, orders, quantity, customers, and products |
| 3 | Year-wise Sales Activity | Analyze annual order and quantity trends |
| 4 | Month-wise Sales Activity | Identify monthly business trends |
| 5 | Store Type Analysis | Compare physical and online stores |
| 6 | Product Category Analysis | Evaluate category-level performance |
| 7 | Top 10 Products | Identify products with the highest quantity |
| 8 | Brand Performance | Compare brand-level activity |
| 9 | Country-wise Customer Analysis | Analyze customer and order activity by country |
| 10 | Delivery Date Availability | Evaluate missing and available delivery dates |
| 11 | Currency-wise Sales Activity | Analyze transaction activity by currency |
| 12 | Exchange Rate Match Validation | Check exchange-rate relationships |
| 13 | Customer Gender Analysis | Analyze customer activity by gender |
| 14 | Category and Brand Analysis | Compare brands within product categories |
| 15 | Store-wise Performance | Analyze individual store activity |
| 16 | Estimated Product Value Analysis | Calculate catalog-price-based estimated values |

### SQL Project Files

| Folder | File Name | Purpose |
|---|---|---|
| `SQL/Schema/` | `Global_Electronics_Database_Schema.sql` | Database schema and table definitions |
| `SQL/Queries/` | `Global_Electronics_Analysis_Queries.sql` | SQL business analysis and queries |

## 8. Python Scripts and Data Processing

Python and Pandas were used for dataset inspection, data quality validation, business analysis, exchange-rate investigation, API integration, and ETL processing.

The project contains 15 Python scripts organized in `Python/Scripts/`.

### Python Script Inventory

| No. | Python Script Name | Purpose |
|---:|---|---|
| 1 | `01_dataset_inventory.py` | Creates a dataset inventory and records dataset structure. |
| 2 | `02_missing_value_profile.py` | Profiles missing values across dataset columns. |
| 3 | `03_missing_value_investigation.py` | Investigates missing values and their distribution. |
| 4 | `04_missing_value_classification.py` | Classifies missing values for data quality assessment. |
| 5 | `05_duplicate_key_validation.py` | Checks duplicate records and key values. |
| 6 | `06_data_type_validation.py` | Validates data types and formats. |
| 7 | `07_value_range_validation.py` | Checks values against expected ranges and business rules. |
| 8 | `08_referential_integrity_validation.py` | Validates relationships between related datasets. |
| 9 | `09_exchange_rate_relationship_validation.py` | Checks relationships between sales and exchange-rate data. |
| 10 | `10_business_field_definition_review.py` | Reviews critical business field definitions. |
| 11 | `11_exchange_rate_value_investigation.py` | Investigates exchange-rate values and related data. |
| 12 | `12_baseline_business_kpis.py` | Calculates baseline business KPIs. |
| 13 | `13_monthly_sales_activity_analysis.py` | Analyzes monthly orders, sales records, and quantity. |
| 14 | `14_api_exchange_rate_integration.py` | Integrates external exchange-rate API data. |
| 15 | `15_exchange_rate_etl_pipeline.py` | Runs the exchange-rate ETL pipeline and records execution logs. |

### Python Processing Outputs

Generated validation and analysis CSV files are stored in:

`10_Outputs/CSV/`

The ETL execution log is:

`etl_pipeline.log`

s

## 9. REST API and ETL Integration

The project includes external exchange-rate API integration using the Frankfurter API.

### API Integration Activities

- External API request handling.
- HTTP response validation.
- JSON response extraction.
- Exchange-rate data processing.
- CSV output generation.
- PostgreSQL database loading.
- ETL execution logging.

**API Reference:** [Frankfurter API](https://www.frankfurter.app/)

API-related Python scripts are maintained in `Python/Scripts/`.

API-generated output files are maintained in `10_Outputs/CSV/`.

### ETL Pipeline Execution Results

The ETL pipeline performs three main stages:

| Stage | Activity |
|---|---|
| Extract | Retrieve exchange-rate data from the API |
| Transform | Process and structure the extracted currency records |
| Load | Insert new records into PostgreSQL |

The pipeline is implemented in:

`Python/Scripts/15_exchange_rate_etl_pipeline.py`

The execution log is maintained in:

`etl_pipeline.log`

**Latest successful execution: December 12, 2026**

| Activity | Result |
|---|---|
| API extraction | Successful |
| Currency records extracted | 29 |
| Data transformation | Successful |
| Transformed records | 29 |
| Database loading | Successful |
| New records loaded | 29 |
| Final pipeline status | Successful |

### API Database Verification

The `api_exchange_rates` table was verified using SQL.

| Date | Currency Records |
|---|---:|
| 2021-02-19 | 32 |
| 2026-12-08 | 29 |
| 2026-12-11 | 29 |
| **Total** | **90** |

The database verification confirmed 90 records across three distinct dates.

An earlier API execution encountered a DNS resolution error on December 10, 2026. The subsequent execution on December 12, 2026 completed successfully and loaded 29 new records.

## 10. Key Business Metrics

The following metrics were calculated from the validated sales dataset.

| Metric | Result |
|---|---:|
| Total sales records | 62,884 |
| Total orders | 26,326 |
| Total quantity | 197,757 |
| Unique customers | 11,887 |
| Unique products sold | 2,492 |
| Stores involved | 58 |
| Currencies | 5 |
| First order date | 2016-01-01 |
| Last order date | 2021-02-20 |

### Store Type Analysis

| Store Type | Sales Records | Total Quantity | Percentage of Records |
|---|---:|---:|---:|
| Physical | 49,719 | 156,446 | 79.11% |
| Online | 13,165 | 41,311 | 20.89% |
| **Total** | **62,884** | **197,757** | **100%** |

### Monthly Sales Activity

- Highest monthly order count: December 2019 – 1,250 orders.
- Highest monthly quantity: December 2019 – 9,343 units.
- Lowest monthly order count: April 2017 – 26 orders.
- Lowest monthly quantity: April 2017 – 161 units.

## 11. Product Category Analysis

Sales records by product category:

| Product Category | Sales Records |
|---|---:|
| Computers | 14,025 |
| Cell phones | 10,158 |
| Music, Movies and Audio Books | 9,169 |
| Audio | 7,489 |
| Games and Toys | 7,061 |
| Home Appliances | 5,865 |
| Cameras and camcorders | 5,559 |
| TV and Video | 3,558 |

## 12. Microsoft Excel Analysis

Microsoft Excel was used for data analysis, KPI reporting, and dashboard development.

The project includes:

- Sales analysis.
- Product analysis.
- Customer analysis.
- Monthly sales activity analysis.
- KPI summaries.
- Dashboard reporting.

### Excel Deliverables

| File | Purpose |
|---|---|
| `Global_Electronics_Sales_Dashboard.xlsx` | Interactive sales analysis and dashboard |
| `13_Monthly_Sales_Activity_Analysis.xlsx` | Monthly sales activity analysis |

**Note:** The Excel workbooks are maintained locally in `10_Outputs/Excel` and are not included in this Github repository.
Both workbooks are organized in `10_Outputs/Excel/`.

## 13. Power BI Dashboard

An interactive Power BI dashboard was developed to present business performance, product analysis, customer insights, data quality, and business storytelling.

### Dashboard Pages

| No. | Dashboard Page | Purpose |
|---:|---|---|
| 1 | Sales Overview | Presents overall sales activity and business KPIs |
| 2 | Product Analysis | Analyzes product, brand, and category performance |
| 3 | Customer Analysis | Presents customer and country-level insights |
| 4 | Data Quality | Highlights missing values and validation findings |
| 5 | Storytelling | Presents business insights through a structured narrative |

### Interactive Dashboard Features

- Interactive slicers and filters.
- Interactive visualizations.
- Drill-through navigation.
- Bookmarks.
- Report-page tooltips.
- Navigation buttons.
- Business storytelling.

### Dashboard Screenshots

The dashboard screenshots are stored in `Documentation/Screenshots/`.

#### 1. Sales Overview

![Sales Overview](Documentation/Screenshots/01_Sales_Overview.png)

#### 2. Product Analysis

![Product Analysis](Documentation/Screenshots/02_Product_Analysis.png)


#### 3. Customer Analysis

![Customer Analysis](Documentation/Screenshots/03_Customer_Analysis.png)

#### 4. Data Quality

![Data Quality](Documentation/Screenshots/04_Data_Quality.png)

#### 5. Storytelling

![Storytelling](Documentation/Screenshots/05_Storytelling.png)


The Power BI report file is maintained locally in `Power_BI/` and is exclueded from this GitHub repository.Dashboard screenshots are provided above for review.

## 14. Project Folder Structure

```text
Project_01_Global_Electronics_Retailer/
│
├── Dataset/
│   └── Original/
│
├── SQL/
│   ├── Queries/
│   │   └── Global_Electronics_Analysis_Queries.sql
│   │
│   └── Schema/
│       └── Global_Electronics_Database_Schema.sql
│
├── Python/
│   └── Scripts/
│       ├── 01_dataset_inventory.py
│       ├── 02_missing_value_profile.py
│       ├── 03_missing_value_investigation.py
│       ├── 04_missing_value_classification.py
│       ├── 05_duplicate_key_validation.py
│       ├── 06_data_type_validation.py
│       ├── 07_value_range_validation.py
│       ├── 08_referential_integrity_validation.py
│       ├── 09_exchange_rate_relationship_validation.py
│       ├── 10_business_field_definition_review.py
│       ├── 11_exchange_rate_value_investigation.py
│       ├── 12_baseline_business_kpis.py
│       ├── 13_monthly_sales_activity_analysis.py
│       ├── 14_api_exchange_rate_integration.py
│       └── 15_exchange_rate_etl_pipeline.py
│
├── Documentation/
│   ├── Project documentation/
│   ├── Source_Documents/
│   └── Screenshots/
│
├── 10_Outputs/
│   ├── CSV/
│   ├── Excel/
│   └── Reports/
│
├── Power_BI/
│
├── README.md
├── requirements.txt
├── .gitignore
└── etl_pipeline.log
```

The `.env` file contains local environment variables and database credentials. It should remain excluded from GitHub using `.gitignore` and must not be published publicly.

## 15. How to Run the Project

### Prerequisites

| Requirement | Purpose |
|---|---|
| Python | Execute Python scripts |
| PostgreSQL | Store and query relational datasets |
| pgAdmin 4 | Manage the PostgreSQL database |
| Microsoft Excel | Open Excel analysis workbooks |
| Power BI Desktop | Open and interact with the Power BI report |
| Git | Manage project version control |

**Dataset prerequisite:** The original CSV datasets are not included in this repository. Obtain the datasets from the official source listed in the Dataset Attribution section and place them in `Dataset/Original/` before executing the scripts.
### Python Environment Setup

Run the following commands from the project root directory in the terminal.

**Step 1. Create a virtual environment**

```bash
python -m venv .venv
```

**Step 2. Activate the environment on Windows**

```powershell
.venv\Scripts\activate
```

**Step 3. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

### Database Setup

1. Install and start PostgreSQL.
2. Create a database named `Global_Electronics_Retailer`.
3. Execute `SQL/Schema/Global_Electronics_Database_Schema.sql`.
4. Import the original datasets into their corresponding tables.
5. Execute the SQL analysis queries from `SQL/Queries/Global_Electronics_Analysis_Queries.sql`.

### Python Execution

1. Place the original source files in `Dataset/Original/`.
2. Activate the Python virtual environment.
3. Configure the required local environment variables and database connection settings.
4. Execute the Python scripts according to their dependencies and workflow.
5. Check generated CSV outputs in `10_Outputs/CSV/`.
6. Review the ETL execution log.

### ETL Pipeline Execution

Run the ETL pipeline from the project root:

```powershell
python .\Python\Scripts\15_exchange_rate_etl_pipeline.py
```

### Excel and Power BI

1. Open the Excel workbooks from `10_Outputs/Excel/`.
2. Open the Power BI report from `Power_BI/`.
3. Interact with dashboard filters, navigation, and report features.

**Note:** Database connection settings and script execution requirements must be configured according to the local environment.

## 16. Important Metric Limitations

- The source sales table does not contain an actual transaction revenue field.
- Calculations based on product catalog prices are estimates and must not be interpreted as actual recognized revenue.
- The dataset contains a high proportion of missing delivery dates. These missing values were not artificially filled.
- The year 2021 represents partial-year data through February 20, 2021.
- Channel-level customer counts may overlap and should not be added to calculate unique overall customers.

## 17. Future Improvements

Potential future improvements include:

- Additional business performance metrics when transaction-level revenue data becomes available.
- More detailed customer segmentation.
- Automated scheduled data refresh.
- Expanded API-based data integration.
- Additional dashboard enhancements.

## 18. Project Status

The core Global Electronics Retailer data analytics project has been completed.

| Project Component                                | Status |
|--------------------------------------------------|---|
| Dataset inspection and validation                | Completed |
| Python data analysis and validation              | Completed |
| PostgreSQL database setup                        | Completed |
| SQL schema and business analysis                 | Completed |
| REST API integration                             | Completed |
| ETL pipeline execution and database verification | Completed |
| Excel analysis and dashboards                    | Completed |
| Power BI dashboards and storytelling             | Completed |
| README                                           | Completed|

## 19. Author

**Name:** Ashwini Mali

**Project:** Global Electronics Retailer – Data Analytics

**GitHub:** https://github.com/Ashwini-data-analytics/Global-Electronics-Retailer-Analytics.git

**LinkedIn:** Add your LinkedIn profile link here.

---

*This project was developed as part of a practical Data Analytics portfolio to demonstrate data validation, SQL analysis, Python-based processing, Excel reporting, API integration, and Power BI dashboard development.*