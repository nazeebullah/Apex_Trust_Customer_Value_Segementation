import pandas as pd
import numpy as np
from src.data.data_ingestion import data_ingestion
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def data_validation(data: pd.DataFrame):
    try:
        customer_data = data.copy()
        duplicates = customer_data.duplicated().sum()
        logging.info(f"the total number of duplicates is {duplicates}")

        duplicate_transactions = customer_data['TransactionID'].duplicated().sum()
        logging.info(f"the total number of duplicated transactions is {duplicate_transactions}")

        unique_customers = customer_data['CustomerID'].nunique()
        logging.info(f"the total number of unique values is {unique_customers}")
        
        gender_distribution = customer_data['CustGender'].value_counts()
        logging.info(f"the gender distribution is {gender_distribution}")

        missing_values = customer_data.isna().sum()
        logging.info(f"the number of missing values are {missing_values}")

        customer_data = customer_data.dropna()
        logging.info("missing values have been dropped successfully if there is any")

        customer_data["TransactionDate"] = pd.to_datetime(customer_data["TransactionDate"], errors='coerce')
        logging.info("the transaction data has been successfully validated and the transaction date has been handled")
        return customer_data
    except Exception as e:
        logging.error("error occured while validating the data: {e}")

    customer_data = data_ingestion()
    data_validation(customer_data)
        
