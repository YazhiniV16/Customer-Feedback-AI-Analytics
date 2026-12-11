
from src.data_loader import load_customer_reviews

from src.data_cleaner import (
    check_missing_values,
    remove_duplicates,
    validate_ratings,
    clean_review_text,
    convert_review_date,
    save_cleaned_data
)

# Load customer reviews
df = load_customer_reviews()

if df is not None:

    # Step 1: Check missing values
    df = check_missing_values(df)

    # Step 2: Remove duplicate records
    df = remove_duplicates(df)

    # Step 3: Validate customer ratings
    df = validate_ratings(df)

    # Step 4: Clean customer review text
    df = clean_review_text(df)

    # Step 5: Convert review date into datetime
    df = convert_review_date(df)

    # Step 6: Save cleaned dataset
    df = save_cleaned_data(df)

    # Display final cleaned dataset
    print("\nFinal dataset:")
    print(df.head())

    # Display final dataset information
    print("\nFinal dataset information:")
    df.info()

    # Display final record count
    print(f"\nFinal record count: {len(df)}")
