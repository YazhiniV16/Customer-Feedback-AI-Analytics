
import pandas as pd
from transformers import pipeline


# Load pretrained sentiment analysis model
def load_sentiment_model():

    print("Loading AI sentiment analysis model...")

    sentiment_model = pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
    )

    print("AI model loaded successfully!")

    return sentiment_model


# Analyze customer review sentiment
def analyze_sentiment(df):

    print("\nStarting customer sentiment analysis...")

    # Load AI model
    sentiment_model = load_sentiment_model()

    # Apply sentiment analysis to each review
    results = sentiment_model(
        df["review_text"].tolist(),
        truncation=True
    )

    # Extract sentiment labels
    df["sentiment"] = [
        result["label"] for result in results
    ]

    # Extract confidence scores
    df["sentiment_score"] = [
        round(result["score"], 4) for result in results
    ]

    print("Sentiment analysis completed!")

    return df


# Save sentiment analysis results
def save_sentiment_results(df):

    output_path = "data/processed/sentiment_analysis_results.csv"

    df.to_csv(output_path, index=False)

    print("\nSentiment results saved successfully!")
    print(f"Saved location: {output_path}")

    return df
