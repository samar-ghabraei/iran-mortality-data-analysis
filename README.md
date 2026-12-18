## Overview

This project analyzes weekly mortality data in Iran from 1395 to 1399 (2016–2021) using Python and PostgreSQL.

The main objective is to design and implement a relational database for storing and managing provincial mortality statistics, and then use SQL queries and data visualization techniques to explore mortality patterns across different years, provinces, age groups, and genders.

The project also integrates provincial population data to calculate and compare mortality-to-population ratios.

## Objectives

- Design a relational database for storing weekly mortality statistics.

- Import and organize mortality data from multiple Excel files.

- Store provincial, demographic, and temporal information in PostgreSQL.

- Perform analytical queries using SQL and Psycopg2.

- Analyze mortality trends across different years and provinces.

- Compare mortality statistics between males and females.

- Calculate provincial mortality-to-population ratios.

- Visualize the results using Python and Matplotlib.

## Technologies Used

- **Python** – Data processing and analysis

- **PostgreSQL** – Relational database management

- **Psycopg2** – Connecting Python to PostgreSQL and executing SQL queries

- **Pandas** – Reading and processing CSV and Excel files

- **NumPy** – Numerical operations

- **Matplotlib** – Data visualization

- **Docker & Docker Compose** – Managing the development environment

- **Jupyter Notebook** – Interactive analysis and experimentation

- **Git & GitHub** – Version control

## Project Structure
```text
iran-mortality-data-analysis/
│
├── data/
│   └── raw/
│       ├── Iran_population.csv
│       └── weekly mortality Excel files
│
├── fonts/
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── scripts/
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```
## Dataset

The project uses weekly mortality statistics for Iran covering five years, from 1395 to 1399.

The dataset contains information about:

- Province

- Week and year

- Gender

- Age group

- Number of deaths

An additional CSV file, Iran_population.csv, contains population figures for 31 Iranian provinces.

## Database Design

The PostgreSQL database consists of three main tables:

| **Table Name** | **Description** |
| --- | --- |
| provinces | Stores province identifiers, names, and population figures|

| dates | Stores weekly date identifiers and their corresponding years|

| weekly_deaths | Stores weekly mortality records by province, gender, and age group|

The weekly_deaths table uses a composite primary key consisting of:

- weeks

- province_id

- gender

- age

This prevents duplicate mortality records from being inserted into the database.

## Data Import and Processing

The raw Excel files are processed using Pandas and imported into PostgreSQL through Psycopg2.

The import process includes:

1. Reading the weekly mortality files.

2. Extracting province, date, gender, age, and death-count information.

3. Populating the database tables.

4. Preventing duplicate records using PostgreSQL's ON CONFLICT DO NOTHING clause.

5. Importing provincial population data and associating it with the corresponding provinces.

## Data Analysis

The following analytical tasks are performed using SQL queries executed through Psycopg2:

**1. Total Annual Mortality**

Calculating the total number of deaths across Iran for each year and displaying the results using a bar chart.

**2. Annual Mortality by Gender**

Comparing male and female mortality totals using a stacked bar chart.

**3. Infant Mortality by Province in 1399**

Identifying the ten provinces with the highest number of deaths among infants aged zero in 1399.

**4. Male and Female Mortality by Province in 1399**

Identifying the province with the highest number of male deaths and the province with the highest number of female deaths.

**5. Infant Mortality by Province in 1395**

Repeating the infant mortality analysis for 1395 and comparing the results with 1399.

**6. Provincial Mortality-to-Population Ratio**

Adding population figures to the provinces table and calculating the ratio of annual deaths to provincial population.

The ratio is calculated as:

**Mortality Ratio = Total Annual Deaths / Province Population**

The results are visualized to compare changes across provinces and years.

**Note:** The population dataset provides one population figure per province. Therefore, the same population value is used for all years in this analysis. The resulting ratios should be interpreted as approximate comparisons rather than exact annual mortality rates.

## Key Findings

The analysis produced the following observations:

- Total reported mortality showed an increasing trend between 1395 and 1399.

- Male mortality was higher than female mortality across the analyzed years.

- Khorasan Razavi had the highest number of infant deaths in both 1395 and 1399.

- The ranking of provinces by infant mortality changed between the two years.

- ehran had the highest provincial mortality counts for both males and females in 1399.

- Provincial mortality-to-population ratios showed changes in provincial rankings over time.

These findings describe the provided dataset and do not necessarily indicate changes in individual mortality risk, since population figures are not available separately for each year.