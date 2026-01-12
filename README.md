# **Healthcare Analytics SQL Project**

### 

## Database and Query Preview

### Database Schema Overview
![PostgreSQL Schema Overview](screenshots/Schema.png)

### Sample Analytical Query Output
![SQL Query Results](screenshots/Query.png)



### Overview



  This project is a small end-to-end healthcare analytics database built using PostgreSQL and Python. The goal of the project was to practice designing a relational schema, generating realistic synthetic data, loading it into a database, and running analytical queries to validate and explore the data.



  Rather than focusing on advanced tooling or frameworks, this project emphasizes fundamentals: schema design, referential integrity, data loading, and SQL-based analysis. It is intended as a learning project and a portfolio example rather than a production system.



### Project Structure



  #### healthcare\_analytics\_sql



  Schema.sql        # Database schema (tables, constraints)

  generate\_data.py      # Python script to generate synthetic seed data

<<<<<<< HEAD
data/

 	patients.csv

 	providers.csv

   	appointments.csv

   	diagnoses.csv

   	billing\_header.csv

   	billing\_line.csv
=======
  data/                 

  &nbsp;	patients.csv

  &nbsp;	providers.csv

  &nbsp;  	appointments.csv

  &nbsp;  	diagnoses.csv

  &nbsp;  	billing\_header.csv

  &nbsp;  	billing\_line.csv
>>>>>>> b5da2d1836f6685ea47b5c1790d9cdc1727bccd3



  Load\_check.sql        # Sanity checks after data import

  Queries\_1.sql         # Analytical and exploratory SQL queries

  README.md



### Technologies Used



  * PostgreSQL 18



  * pgAdmin 4



  * Python 3.13



  * SQL



  * VS Code





### What This Project Demonstrates



* Designing a relational schema from scratch



* Working with PostgreSQL enums, constraints, and foreign keys



* Generating synthetic data using Python



* Importing and validating data safely



* Writing structured analytical SQL queries



Organizing a small but complete data project







### Schema Design



The database models a simplified healthcare system with minimal tables. The core tables are:



  * Departments: Medical departments such as General Practice, Cardiology, etc.



  * Patients: Basic demographic information.



  * Providers: Physicians, specialists, and technicians assigned to departments.



  * Appointments: Links patients and providers, with status and timing fields.



  * Diagnoses: Diagnoses recorded per appointment, including severity and chronic flags.



  * BillingHeader: One billing record per appointment.



  * BillingLine: Line-item charges linked to a billing record.



The schema enforces:



  * Foreign key relationships between tables



  * Enum types for statuses and categories



  * One primary diagnosis per appointment using a unique constraint



  * Cascading deletes where appropriate



  * The schema was created directly inside PostgreSQL using the query editor and then saved locally as SchemaPSQL.sql for version control.





### Data Generation


To populate the database, I wrote a Python script called generate\_data.py.



This script:



  Generates realistic but synthetic healthcare data



  Ensures foreign key relationships are respected



  Produces CSV files for each table



  Keeps the dataset intentionally small for readability and debugging



  The script outputs all CSV files into the data/ directory.



  This approach allowed me to separate data generation logic from database logic and regenerate the dataset easily if the schema changed.



### 

### Data Loading



Instead of relying on server-side COPY commands, the CSV files were imported using pgAdmin’s Import/Export Data tool.



This avoided file permission issues and made the loading process more transparent.



Each table was imported in dependency order:



  Patients



  Providers



  Appointments



  Diagnoses



  BillingHeader



  BillingLine



### 

### Sanity Checks



After loading the data, I ran a set of validation queries stored in Load\_check.sql.



These checks verified:



Row counts per table



No orphaned foreign key records



One-to-one relationships where expected



That all tables were populated successfully



Example checks included verifying that all appointments reference valid patients and providers.





### Data Analysis



Further exploration and analysis was done in Queries\_1.sql.



These queries focus on:



  Appointment status distribution



  Diagnosis frequency and severity



  No-show rates by appointment type



  Billing totals and patient vs insurance payments



  Department-level insights



  The purpose here was not advanced analytics, but to demonstrate the ability to reason about data using SQL and extract meaningful summaries.



<<<<<<< HEAD
=======
### 

### What This Project Demonstrates



  * Designing a relational schema from scratch



  * Working with PostgreSQL enums, constraints, and foreign keys



  * Generating synthetic data using Python
  


  * Importing and validating data safely



  * Writing structured analytical SQL queries



  * Organizing a small but complete data project

>>>>>>> b5da2d1836f6685ea47b5c1790d9cdc1727bccd3




### Possible Improvements



There are several directions in which this project could be extended in the future.



A graphical user interface could be added to interact with the database directly. This could be designed as a simple internal system that receptionists or staff from different departments could use to insert and update records without writing SQL manually.



Further analysis could also be done using Python or visualization tools such as Power BI to explore trends in appointments, diagnoses, and billing in a more visual and interactive way.



As the dataset grows, additional optimization of the tables and queries could be performed, including indexing strategies and query tuning to improve performance.



Finally, a small backend API layer could be built on top of the database to expose controlled endpoints for creating, reading, and updating records, making the system easier to integrate with other applications.

### 

### Notes



This project is intentionally simple and focused on fundamentals. The goal was to demonstrate confidence working with databases end-to-end rather than to replicate a production healthcare system.

