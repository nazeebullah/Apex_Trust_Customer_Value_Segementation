import pandas as pd
import numpy as np
from datetime import datetime
import logging
from src.data.data_ingestion import data_ingestion
from src.data.data_validation import data_validation

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class feature_eng:

    @staticmethod
    def calculate_rfm_metrics(data: pd.DataFrame):
        try:
            reference_date = data["TransactionDate"].max() + pd.Timedelta(days=1)
            print(f"Reference date for Recency calculation: {reference_date.date()}")

            # Calculate RFM metrics for each customer
            rfm_df = data.groupby('CustomerID').agg({
                'TransactionDate': lambda x: (reference_date - x.max()).days,  # Recency
                'TransactionID': 'count',
                'TransactionAmount': 'sum'
            }).reset_index()

            rfm_df.columns = ['CustomerID', 'Recency', 'Frequency', 'Monetary']
            logging.info(f"RFM data have been successfully created:\n{rfm_df.head()}")

            customer_demographics = data.groupby('CustomerID').agg({
                'CustomerDOB': 'first',
                'CustGender': 'first',
                'CustLocation': 'first',
                'CustAccountBalance': 'last'
            }).reset_index()
            logging.info(f"Customer demographics data have been successfully created:\n{customer_demographics.head()}")

            rfm_data = rfm_df.merge(customer_demographics, on='CustomerID', how='left')
            logging.info(f"Final RFM data have been successfully created:\n{rfm_data.head()}")
            return rfm_data

        except Exception as e:
            logging.error(f"Error occurred while calculating the RFM metrics & data: {e}")
            return None

    @staticmethod
    def calculating_rfm_scores(data: pd.DataFrame):
        try:
            # Recency: lower recency = better (more recent)
            data['R_Score'] = pd.qcut(data['Recency'], 5, labels=[5, 4, 3, 2, 1])
            # Frequency: higher frequency = better
            data['F_Score'] = pd.qcut(data['Frequency'], 5, labels=[1, 2, 3, 4, 5])
            # Monetary: higher monetary value = better
            data['M_Score'] = pd.qcut(data['Monetary'], 5, labels=[1, 2, 3, 4, 5])

            data[['R_Score', 'F_Score', 'M_Score']] = data[['R_Score', 'F_Score', 'M_Score']].astype(int)
            data['RFM_Score'] = data['R_Score'] + data['F_Score'] + data['M_Score']

            logging.info("RFM scores have been successfully calculated....")
            logging.info(f"\n{data}")
            return data

        except Exception as e:
            logging.error(f"Error occurred while calculating RFM scores: {e}")
            return None


customer_data = data_ingestion()
if customer_data is not None:
    customer_data = data_validation(customer_data)

if customer_data is not None:
    customer_data = feature_eng.calculate_rfm_metrics(customer_data)

if customer_data is not None:
    customer_data = feature_eng.calculating_rfm_scores(customer_data)