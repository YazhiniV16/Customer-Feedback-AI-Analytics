
import pandas as pd

# Path to the customer reviews CSV file
DATA_PATH = "data/raw/customer_reviews.csv"


def load_customer_reviews():
    """
    Load customer reviews from the CSV file.
    """

    try:
        df = pd.read_csv(DATA_PATH)

        print("Customer reviews loaded successfully!")
        print(f"Total records: {len(df)}")

        return df

    except FileNotFoundError:
        print("Error: Customer reviews CSV file not found.")
        return None
