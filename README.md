# Sales-Data-Analysis
Sales Data Analysis using Pandas
Day 1 - Dataset Understanding

Objective

The objective of Day 1 is to understand the structure of the dataset before performing any analysis. Understanding the data is the first step in every Data Analytics project because incorrect assumptions about the dataset can lead to inaccurate analysis and business decisions.

The goal is to:

Load the dataset successfully.
Explore its structure.
Understand each column.
Identify data types.
Examine statistical properties.
Verify whether the dataset is ready for analysis.
Dataset Information

Dataset Name:
Sample Superstore

Domain:
Retail Sales

Dataset Type:
Structured CSV Dataset

Business Context

A retail company wants to analyze its sales performance across different regions, customer segments, and product categories to improve profitability and make data-driven business decisions.

Libraries Used
import pandas as pd
Tasks Performed
1. Importing Pandas
import pandas as pd
Purpose

Pandas is the most widely used Python library for data manipulation and analysis. It provides DataFrame and Series objects that allow efficient handling of structured datasets.

2. Loading the Dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")
Purpose

Loaded the Superstore dataset into a Pandas DataFrame for analysis.

Challenge Faced

Initially, the dataset could not be loaded because of:

Incorrect file path
Different folder locations
Unicode encoding error
Solution
Verified the current working directory.
Checked available files using os.listdir().
Used the appropriate encoding (latin1) to successfully load the dataset.
Learning

In real-world projects, loading the data correctly is often the first challenge. File paths and encodings must always be verified before starting the analysis.

3. Viewing First Five Records
df.head()
Purpose

Displays the first five rows of the dataset.

Observation
Verified that the dataset loaded correctly.
Understood the structure of the columns.
Confirmed that each row represents a customer order.
4. Viewing Last Five Records
df.tail()
Purpose

Displays the last five rows of the dataset.

Observation
Verified that the dataset is complete.
Confirmed there were no unexpected records at the end of the dataset.
5. Random Sampling
df.sample(5)
Purpose

Displays five random records.

Observation
Random sampling helps verify that data appears consistent across the dataset.
Useful for quickly inspecting data quality.
6. Dataset Dimensions
df.shape
Purpose

Returns the number of rows and columns.

Observation
The dataset contains thousands of sales records.
It includes multiple business-related attributes such as customer details, products, regions, sales, discounts, and profit.
7. Column Names
df.columns
Purpose

Displays all column names.

Observation

The dataset contains information related to:

Customer Details
Product Information
Shipping Details
Sales Information
Geographic Information
8. Dataset Information
df.info()
Purpose

Provides an overview of the dataset.

Observation

This function helped identify:

Number of records
Number of columns
Data types
Memory usage
Missing values

This is one of the most important functions used before data cleaning.

9. Statistical Summary
df.describe()
Purpose

Provides descriptive statistics for numerical columns.

Observation

The summary includes:

Mean
Standard Deviation
Minimum Value
Maximum Value
Quartiles (25%, 50%, 75%)

These statistics provide a quick understanding of the distribution of sales, quantity, discount, and profit.

10. Data Types
df.dtypes
Purpose

Displays the data type of each column.
Numerical columns are used for mathematical analysis.
Categorical columns are used for grouping and filtering.
Date columns should be converted to datetime format for time-series analysis.

Skills Practiced
Importing libraries
Reading CSV files
Working with file paths
Handling encoding errors
Exploring datasets
Understanding DataFrames
Identifying data types
Basic descriptive analysis

Key Learnings
Always verify the dataset before starting analysis.
Never assume the file path is correct; check the working directory first.
Encoding issues are common with CSV files and can often be solved using latin1 or cp1252.
Exploratory Data Analysis begins with understanding the dataset, not with plotting charts.
Writing observations after each step makes the notebook more professional and easier to explain during interviews.
Conclusion

Day 1 focused on understanding the Superstore dataset and preparing it for analysis. The dataset was successfully loaded after resolving file path and encoding issues. Basic exploration confirmed the dataset structure, column information, statistical properties, and data types. This foundation ensures that subsequent stages—data cleaning, feature engineering, exploratory analysis, and visualization—can be performed accurately.

Next Steps (Day 2)

The next phase will focus on Data Cleaning, including:

Checking missing values
Identifying duplicate records
Converting date columns to datetime
Exploring unique values
Validating data quality
Preparing the dataset for analysis
