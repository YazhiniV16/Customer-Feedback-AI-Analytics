
import streamlit as st
import pandas as pd
import plotly.express as px
import ollama


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Customer Feedback Analytics",
    page_icon="📊",
    layout="wide"
)


# =====================================
# LOAD DATA
# =====================================

@st.cache_data
def load_data():
    return pd.read_csv(
        "data/processed/sentiment_analysis_results.csv"
    )


df = load_data()


# =====================================
# DASHBOARD TITLE
# =====================================

st.title("📊 Customer Feedback AI Analytics")

st.write(
    "Analyze customer feedback using AI-powered sentiment analysis."
)


# =====================================
# SIDEBAR FILTERS
# =====================================

st.sidebar.header("Dashboard Filters")

product_options = ["All"] + sorted(
    df["product"].dropna().unique().tolist()
)

selected_product = st.sidebar.selectbox(
    "Select Product",
    product_options
)

sentiment_options = ["All", "POSITIVE", "NEGATIVE"]

selected_sentiment = st.sidebar.selectbox(
    "Select Sentiment",
    sentiment_options
)


# =====================================
# APPLY FILTERS
# =====================================

filtered_df = df.copy()

if selected_product != "All":
    filtered_df = filtered_df[
        filtered_df["product"] == selected_product
    ]

if selected_sentiment != "All":
    filtered_df = filtered_df[
        filtered_df["sentiment"] == selected_sentiment
    ]


# =====================================
# KPI METRICS
# =====================================

st.subheader("Customer Feedback Overview")

total_reviews = len(filtered_df)

positive_reviews = (
    filtered_df["sentiment"] == "POSITIVE"
).sum()

negative_reviews = (
    filtered_df["sentiment"] == "NEGATIVE"
).sum()

average_rating = (
    filtered_df["rating"].mean()
    if total_reviews > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Reviews", total_reviews)

col2.metric("Positive Reviews", positive_reviews)

col3.metric("Negative Reviews", negative_reviews)

col4.metric("Average Rating", f"{average_rating:.2f} / 5")


st.divider()


# =====================================
# SENTIMENT DISTRIBUTION
# =====================================

st.subheader("Sentiment Distribution")

if not filtered_df.empty:

    sentiment_counts = (
        filtered_df["sentiment"]
        .value_counts()
        .reset_index()
    )

    sentiment_counts.columns = ["Sentiment", "Count"]

    fig = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Count",
        title="Positive vs Negative Reviews",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.info("No reviews found for the selected filters.")


st.divider()


# =====================================
# PRODUCT-WISE SENTIMENT ANALYSIS
# =====================================

st.subheader("Product-Wise Sentiment Analysis")

if not filtered_df.empty:

    product_sentiment = (
        filtered_df.groupby(
            ["product", "sentiment"]
        )
        .size()
        .reset_index(name="Review Count")
    )

    fig = px.bar(
        product_sentiment,
        x="product",
        y="Review Count",
        color="sentiment",
        barmode="group",
        title="Sentiment Comparison by Product"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


st.divider()


# =====================================
# CUSTOMER RATING ANALYSIS
# =====================================

st.subheader("Customer Rating Distribution")

if not filtered_df.empty:

    rating_counts = (
        filtered_df["rating"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    rating_counts.columns = ["Rating", "Count"]

    fig = px.bar(
        rating_counts,
        x="Rating",
        y="Count",
        title="Distribution of Customer Ratings",
        text="Count"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


st.divider()


# =====================================
# CUSTOMER REVIEW TABLE
# =====================================

st.subheader("Customer Reviews")

if not filtered_df.empty:

    st.dataframe(
        filtered_df[
            [
                "review_id",
                "product",
                "rating",
                "review_text",
                "sentiment",
                "sentiment_score"
            ]
        ],
        use_container_width=True
    )

else:
    st.info("No customer reviews available.")


# =====================================
# DOWNLOAD CUSTOMER FEEDBACK REPORT
# =====================================

st.divider()

st.subheader("📥 Download Customer Feedback Report")

# Download filtered customer reviews as CSV
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Customer Reviews (CSV)",
    data=csv_data,
    file_name="customer_feedback_report.csv",
    mime="text/csv"
)

# =====================================
# AI-GENERATED CUSTOMER FEEDBACK INSIGHTS
# =====================================

st.divider()

st.subheader("🤖 AI Customer Feedback Insights")

st.write(
    "Generate business insights from customer reviews using a local AI model."
)

if st.button(
    "Generate AI Insights",
    disabled=filtered_df.empty
):

    # Prepare customer review data
    review_context = "\n".join(
        [
            f"Product: {row['product']} | "
            f"Rating: {row['rating']} | "
            f"Sentiment: {row['sentiment']} | "
            f"Review: {row['review_text']}"
            for _, row in filtered_df.iterrows()
        ]
    )

    prompt = f"""
    Analyze the following customer feedback.

    Identify:

    1. Overall customer satisfaction.
    2. What customers like.
    3. Common customer complaints.
    4. Products receiving negative feedback.
    5. Three actionable business recommendations.

    Use only the evidence in the reviews.
    Do not invent customer feedback or statistics.
    Keep the explanation simple and professional.

    Customer Reviews:

    {review_context}
    """

    try:

        with st.spinner("AI is analyzing customer feedback..."):

            response = ollama.chat(
            model="qwen2.5:3b",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            ai_insights = response["message"]["content"]

        st.success("AI insights generated successfully!")

        st.markdown(ai_insights)

        st.download_button(
    label="Download AI Insights",
    data=ai_insights,
    file_name="customer_feedback_ai_insights.txt",
    mime="text/plain"
)

    except Exception as e:

        st.error(
            f"Unable to generate AI insights: {e}"
        )
