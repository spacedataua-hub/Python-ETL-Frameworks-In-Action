Python-ETL-Frameworks-In-Action

This project is a Data Engineering showcase designed to demonstrate a robust, automated ETL (Extract, Transform, Load) microservice. The application accepts raw CRM data via a REST API, cleans and standardizes it, validates data quality using industry-standard tools, and simulates loading it into a data warehouse (Google BigQuery). It highlights best practices in API development, data validation, and automated testing.

Project Workflow
The pipeline follows a strict ETL logic designed to handle data from external systems:

Ingestion (Extract): The service exposes a REST API endpoint (POST /crm-data). It accepts JSON payloads sent from an external CRM system.

Processing (Transform): The system parses the raw JSON. It cleans the data by removing empty records and standardizing column names (snake_case). It processes nested structures into a flat tabular format.

Quality Assurance (Validate): Before saving, the data undergoes rigorous validation. Rules are applied (e.g., checking email formats) to ensure no garbage data enters the system.

Storage (Load): Once validated, the clean data is written to Google BigQuery for analytics.

Project Structure & File Descriptions
Here is the detailed breakdown of the repository structure and the purpose of every file:

app/main.py

Role: Orchestrator / Entry Point.

Description: This is the heart of the application. It initializes the FastAPI app, defines the API endpoints (routes), and coordinates the logic by calling the transform, validate, and load functions in the correct order.

app/transform.py

Role: Data Transformation Logic.

Description: This module handles the "T" in ETL. It accepts raw JSON dictionaries and converts them into Pandas DataFrames. It is responsible for cleaning column names (converting to snake_case) and removing invalid rows (like missing IDs).

app/validate.py

Role: Data Quality Assurance.

Description: This module uses the Great Expectations library to enforce strict data rules. It checks if email addresses match the correct regex pattern and ensures date fields are valid. If data fails these checks, the pipeline stops to prevent bad data from entering the database.

app/load.py

Role: Destination Adapter.

Description: This is a mock module simulating the connection to Google BigQuery. In a production environment, this would contain the actual BigQuery client code to upload the DataFrame.

test_etl.py

Role: Automated Testing Suite.

Description: This file contains unit tests written in pytest. It verifies that the transformation logic works correctly, that the validation catches bad data, and that the loading function returns the expected success status.

requirements.txt

Role: Dependency Management.

Description: A list of all external Python libraries required to run this project (FastAPI, Pandas, Great Expectations, Uvicorn).

README.md

Role: Project Documentation.

Description: The file you are reading right now. It provides the overview, installation instructions, and explanation of the project.

Tech Stack & Frameworks
FastAPI: For high-performance API creation.

Pandas: For efficient data manipulation.

Great Expectations: For ensuring data quality.

Pytest: For reliable code testing.

Uvicorn: For running the server.

How to Run
Installation Clone the repository and install dependencies: pip install -r requirements.txt

Start Server Run the application: uvicorn app.main:app --reload

Testing Run the tests: pytest test_etl.py

