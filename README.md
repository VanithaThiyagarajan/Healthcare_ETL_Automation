****Healthcare ETL Testing Automation Framework

Project Overview****

A configuration-driven ETL testing automation framework developed to validate healthcare payer data across different layers of the Databricks Medallion Architecture.

The project demonstrates automated data quality validation, source-to-target reconciliation, transformation testing, reusable test functions and CI/CD integration.

**Technology Stack**
- Python
- PySpark
- Pytest
- Spark SQL
- Databricks
- Delta Lake
- GitHub
- Jenkins (integration in progress)
  Healthcare Domain

The project uses synthetic healthcare payer datasets:
- Member data
- Claims data
- Claim transaction data

**Project Architecture**
Source CSV Files
       |
       v
   Bronze Layer
   (Raw Data)
       |
       v
   Silver Layer
   (Cleansed Data)
       |
       v
   Gold Layer
   (Business Transformations)

  ## Automated Validation Coverage

| Validation Scenario | Source to Bronze | Bronze to Silver |
|---|---|---|
| Row Count Validation | Yes | Yes |
| Schema Validation | Yes | Yes |
| Data Comparison | Yes | Yes |
| Null Validation | N/A | Yes |
| Duplicate Validation | N/A | Yes |
| Transformation Validation | N/A | Yes |
**Framework Features**
- Configuration-driven test execution across multiple tables.
- Reusable PySpark validation functions.
- Pytest fixtures and parametrization.
- Dynamic schema validation.
- Bidirectional data comparison using exceptAll().
- Duplicate and NULL record handling.
- Technical column exclusion based on configuration.
- Datatype and column order alignment.
- Consolidated validation reporting.
- Detailed mismatch identification.
- Pytest exit code handling for automated job failure detection.
  ## Framework Components
| File | Description |
|---|---|
| config.py | Table configurations and expected values |
| conftest.py | Pytest fixtures and consolidated reporting |
| validation.py | Reusable validation functions |
| test_source_bronze.py | Source-to-Bronze validations |
| test_bronze_silver.py | Bronze-to-Silver validations |
| pytest runner | Automated test execution |
| Data setup notebooks | Data ingestion and transformation |

****CI/CD Architecture**
GitHub Repository
       |
       v
     Jenkins
       |
       v
 Databricks Job
       |
       v
 Pytest Execution
       |
       v
 Validation Results
 
 GitHub integration, Databricks Job execution and automated job failure detection have been successfully implemented. Jenkins integration is in progress.
**Data Privacy**
This project is developed for learning and demonstration purposes using synthetic healthcare datasets. No real patient information or protected health information is used.

Author
Vanitha Thiyagarajan
QA Professional | ETL Testing | Data Validation | SQL | Python | PySpark | Pytest**
