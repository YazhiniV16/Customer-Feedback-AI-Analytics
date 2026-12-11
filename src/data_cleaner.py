import pandas as pd

def check_missing_values(df):

    """
    Check missing values in customer reviews.
    """

    print("\nChecking missing values...")

    missing_values = df.isnull().sum()

    print("\nMissing values in each column:")
    print(missing_values)

    total_missing = missing_values.sum()

    print(f"\nTotal missing values: {total_missing}")

    return df


def remove_duplicates(df):

    """
    Remove duplicate customer reviews.
    """

    print("\nChecking duplicate records...")

    duplicates = df.duplicated().sum()

    print(f"Total duplicate records: {duplicates}")

    df = df.drop_duplicates()

    print(f"Records after removing duplicates: {len(df)}")

    return df


# Step 3: Validate customer ratings
def validate_ratings(df):

    """
    Validate customer ratings between 1 and 5.
    """

    print("\nValidating customer ratings...")

    invalid_ratings = df[
        (df["rating"] < 1) | (df["rating"] > 5)
    ]

    print(f"Invalid ratings found: {len(invalid_ratings)}")

    df = df[
        (df["rating"] >= 1) & (df["rating"] <= 5)
    ]

    print(f"Records after rating validation: {len(df)}")

    return df


# Step 4: Clean customer review text
def clean_review_text(df):

    """
    Clean unnecessary spaces from customer reviews.
    """

    print("\nCleaning customer review text...")

    # Remove leading and trailing spaces
    df["review_text"] = df["review_text"].str.strip()

    # Replace multiple spaces with a single space
    df["review_text"] = df["review_text"].str.replace(
        r"\s+", " ", regex=True
    )

    print("Customer review text cleaned successfully!")

    return df

# Step 5: Convert review date into datetime
def convert_review_date(df):

    """
    Convert review_date column into datetime format.
    """

    print("\nConverting review dates into datetime...")

    df["review_date"] = pd.to_datetime(
        df["review_date"],
        errors="coerce"
    )

    print("Review dates converted successfully!")

    print("\nReview date datatype:")
    print(df["review_date"].dtype)

    return df
def save_cleaned_data(df):
    """
    Save cleaned customer reviews into a CSV file.
    """
    import os

    output_path = "data/processed/cleaned_reviews.csv"

    # Create processed folder if it does not exist
    os.makedirs("data/processed", exist_ok=True)

    # Save cleaned DataFrame
    df.to_csv(output_path, index=False)

    print("\nCleaned dataset saved successfully!")
    print(f"Saved location: {output_path}")

    return df