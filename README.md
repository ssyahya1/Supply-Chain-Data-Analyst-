# Supply Chain Analytics Dashboard

A Streamlit-based Supply Chain Analytics Dashboard that connects with a MySQL database and provides interactive insights about products, inventory, pricing, and availability.

## Project Overview

This project demonstrates how data analytics can be used to monitor supply chain performance. The dashboard retrieves product data from a MySQL database and presents important business insights through interactive charts and KPIs.

The application helps analyze:

* Product performance
* Inventory levels
* Product categories
* Pricing trends
* Product availability

## Features

### Main Dashboard

* Total number of products
* Average product price
* Total stock quantity
* Average availability
* Overview charts

### Product Analysis

* Product type distribution
* Product category comparison
* Product insights

### Inventory Analysis

* Stock analysis by product type
* Inventory overview
* Stock-level monitoring

### Price Analysis

* Price distribution
* Average pricing analysis
* Expensive and low-cost products

### Raw Data

* View complete product database records

## Technologies Used

* Python
* Streamlit
* MySQL
* Pandas
* Plotly
* MySQL Connector

## Project Structure

```
Supply Chain/
│
├── app.py
├── database.py
├── pages/
│   ├── 1_Product_Analysis.py
│   ├── 2_Inventory_Analysis.py
│   ├── 3_Price_Analysis.py
│   └── 4_Raw_Data.py
│
├── requirements.txt
└── README.md
```

## Database Setup

Create a MySQL database:

```sql
CREATE DATABASE supply_chain;
```

Create the products table with required columns:

```sql
CREATE TABLE products(
    SKU VARCHAR(50),
    Product_type VARCHAR(50),
    Price FLOAT,
    Availability FLOAT,
    `Stock levels` INT
);
```

Update your MySQL credentials in `database.py`:

```python
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="supply_chain"
)
```

## Installation

Clone the repository:

```bash
git clone your_repository_link
```

Install required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Requirements

The project requires:

* Python 3.x
* MySQL Server
* Streamlit
* Pandas
* Plotly
* MySQL Connector

## Future Improvements

* Add supplier analysis
* Add sales forecasting
* Add inventory prediction model
* Add user authentication
* Deploy online dashboard

## Author

Created as a Data Analytics / Machine Learning portfolio project.
