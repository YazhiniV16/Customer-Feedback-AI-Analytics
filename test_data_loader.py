
from src.data_loader import load_customer_reviews

# Load customer reviews
df = load_customer_reviews()

if df is not None:

    print("\nFirst 5 customer reviews:")
    print(df.head())

    print("\nDataset information:")
    df.info()

    print("\nColumn names:")
    print(df.columns.tolist())
