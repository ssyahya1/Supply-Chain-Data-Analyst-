import pandas as pd
import mysql.connector


def load_data():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Your_Password",
        database="supply_chain"
    )

    query = "SELECT * FROM products"

    df = pd.read_sql(query, connection)

    connection.close()

    return df