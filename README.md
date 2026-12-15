# Customer Feedback AI Analytics

An end-to-end Customer Feedback Analytics project that combines Python, Pandas, NLP, Generative AI, and Streamlit to analyze customer reviews and generate actionable business insights.

## Project Overview

This project processes customer reviews, cleans the data, classifies review sentiment using a pretrained DistilBERT model, and generates business insights using a locally running Qwen 2.5 model through Ollama.

An interactive Streamlit dashboard allows users to explore customer feedback, analyze sentiment, and download reports.

## Architecture

Customer Reviews CSV  
↓  
Data Loading using Pandas  
↓  
Data Cleaning and Validation  
↓  
Sentiment Analysis using DistilBERT  
↓  
Processed Sentiment Results  
↓  
Streamlit Analytics Dashboard  
↓  
AI-Generated Insights using Ollama  
↓  
Downloadable Reports

## Technologies Used

- **Programming:** Python
- **Data Processing:** Pandas
- **Machine Learning / NLP:** Hugging Face Transformers, DistilBERT
- **Deep Learning Framework:** PyTorch
- **Generative AI:** Ollama, Qwen 2.5 3B
- **Dashboard:** Streamlit
- **Visualization:** Plotly
- **Version Control:** Git and GitHub

## Key Features

- Load customer reviews from CSV files.
- Check missing values and remove duplicate records.
- Validate customer ratings.
- Clean review text and convert dates.
- Perform AI-powered positive and negative sentiment classification.
- Calculate sentiment confidence scores.
- Visualize sentiment distribution.
- Analyze sentiment by product.
- Filter reviews by product and sentiment.
- Generate AI-powered customer feedback summaries and recommendations.
- Download customer review data and AI insights.

## Application Screenshots

### Customer Feedback Dashboard

![Customer Feedback Dashboard](screenshots/Dashboard.png)

### Sentiment Analysis

![Sentiment Analysis](screenshots/Sentiment_Analysis.png)

### AI-Generated Business Insights

![AI Insights](screenshots/AI_Insights.png)
## Project Structure

```text
Customer_Feedback_AI_Analytics/
│
├── data/
│   ├── raw/
│   │   └── customer_reviews.csv
│   │
│   └── processed/
│       ├── cleaned_reviews.csv
│       └── sentiment_analysis_results.csv
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaner.py
│   └── sentiment_analyzer.py
│
├── app.py
├── test_data_loader.py
├── test_data_cleaner.py
├── test_sentiment_analyzer.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Customer-Feedback-AI-Analytics.git
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Navigate to the project directory

```bash
cd Customer-Feedback-AI-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment on Windows

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install and configure Ollama

Install Ollama from https://ollama.com/

Download the Qwen model:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running before using the AI insights feature.

### 7. Run the Streamlit application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## AI Models

**Sentiment Analysis:**  
`distilbert-base-uncased-finetuned-sst-2-english`

Used to classify customer reviews as positive or negative and generate confidence scores.

**Generative AI:**  
`qwen2.5:3b`

Used through Ollama to summarize customer feedback and generate business recommendations.

## Future Enhancements

- Add more customer review datasets.
- Support multiclass sentiment classification.
- Add aspect-based sentiment analysis.
- Integrate a cloud-based data warehouse.
- Automate data ingestion and processing.
- Deploy the dashboard to a cloud platform.

## Learning Outcomes

This project demonstrates practical experience in Python data processing, data cleaning, NLP-based sentiment classification, local LLM integration, interactive dashboard development, and end-to-end AI application building.