from src.connections.mongo_db import MongoDBConnection
import logging
import pandas as pd
from config.constant import Input_data_path
import os

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )

def data_ingestion():
    try:
        # getting the collection and loading the data
        #data_connector = MongoDBConnection()
        #collection = data_connector.get_collection()
        #df = pd.DataFrame(list(collection.find()))
        #if "_id" in df.columns:
            #df = df.drop("_id", axis=1)
        #logging.info(f"data has been successfully loaded ....")
        #print(df.head())
        #os.makedirs(os.path.dirname(Input_data_path), exist_ok=True)
        #df.to_csv(Input_data_path)
        df = pd.read_csv(Input_data_path)
        df = df[df["CustomerID"] != 'C2867825']
        print(df.head())
        return df

    except Exception as e:
        logging.error(f"Error in data ingestion: {e}")
        return None


data_ingestion()

