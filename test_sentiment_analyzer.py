
import pandas as pd

from src.sentiment_analyzer import (
    analyze_sentiment,
    save_sentiment_results
)


# Step 1: Load cleaned customer reviews
input_path = "data/processed/cleaned_reviews.csv"

df = pd.read_csv(input_path)

print("Cleaned customer reviews loaded successfully!")
print(f"Total reviews: {len(df)}")


# Step 2: Perform AI sentiment analysis
df = analyze_sentiment(df)


# Step 3: Display sentiment predictions
print("\nCustomer sentiment analysis results:")

print(
    df[["review_text", "sentiment", "sentiment_score"]]
)


# Step 4: Display sentiment distribution
print("\nSentiment distribution:")

print(df["sentiment"].value_counts())


# Step 5: Save sentiment analysis results
df = save_sentiment_results(df)


print("\nAI sentiment analysis completed successfully!")
