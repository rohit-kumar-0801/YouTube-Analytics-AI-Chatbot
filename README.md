
# 🎬 YouTube Analytics AI Chatbot
### AI-Powered Business Intelligence Assistant using Generative AI

An interactive YouTube Analytics application built with **Python, Streamlit, Pandas, and Google Gemini AI**. It transforms YouTube trending video data into meaningful business insights through interactive analytics, natural-language questions, and automated performance reporting.

## 🚀 Project Overview

The YouTube Analytics AI Chatbot helps users understand YouTube content performance without manually analysing large datasets.

Users can explore video statistics, identify top-performing channels, analyse category distribution, and generate business performance reports using a conversational AI interface.

## 🎯 Business Problem

YouTube datasets contain large amounts of information about views, likes, comments, channels, and video categories.

Extracting useful insights manually can be time-consuming.

This project addresses that problem by combining data analytics, interactive visualisation, and Generative AI to simplify performance analysis and business decision-making.

## ✨ Key Features

### 1. Interactive Analytics Dashboard
- Total video count
- Total views and likes
- Engagement rate
- Channel performance overview

### 2. Channel Performance Analysis
- Top 5 YouTube channels by views
- Channel-level performance metrics
- Video performance comparisons

### 3. Category-Wise Analytics
- Video distribution across categories
- Category-level performance exploration
- Identification of popular categories

### 4. AI-Powered Chatbot
- Ask questions in natural language
- Retrieve dataset-based analytics
- Get channel performance insights
- Receive AI-generated business explanations

### 5. Automated Business Reporting
- Executive performance summary
- Key performance indicators
- Business findings
- Three actionable recommendations
- Illustrative revenue estimates with disclaimers

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web application |
| Pandas | Data cleaning and analysis |
| Google Gemini AI | Generative AI responses |
| CSV | Dataset storage |
| GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

## 📊 Dataset Description

**Dataset:** US/India YouTube Trending Video Statistics (Indian dataset)

Main dataset: `youtube_app_data.csv`

The dataset contains 16,307 trending records and 18 columns, including:

- Video ID
- Trending date
- Video title
- Channel title
- Category ID
- Views
- Likes
- Dislikes
- Comment count
- Engagement rate
- Category name

**Note:** Trending records are not necessarily unique videos. The application uses distinct video IDs for unique-video calculations where specified.

## 🏗️ Application Architecture

```text
       YouTube Trending Dataset
                 |
                 v
          CSV Data Loading
                 |
                 v
        Data Processing
             Pandas
                 |
          +------+------+
          |             |
          v             v
   Analytics Engine   KPI Calculations
          |             |
          +------+------+
                 |
                 v
        Streamlit Dashboard
                 |
                 v
         User Question
                 |
                 v
       Analytics Query Logic
                 |
          +------+------+
          |             |
          v             v
    Direct Analytics   Gemini AI
          |             |
          +------+------+
                 |
                 v
       Business Insights
       and AI Responses
```

## 💡 Example Questions

Users can ask:

1. How many unique videos are available in the dataset?
2. Show the top 5 YouTube channels by views.
3. Show category-wise video distribution.
4. Which channel has the highest views?
5. What is the engagement rate?
6. Generate a complete YouTube business performance report.
7. Recommend strategies to improve channel performance.

## 📈 Business Applications

- Social media performance analysis
- Digital marketing analytics
- Content performance evaluation
- Channel benchmarking
- Data-driven business recommendations

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Google Gemini API key
- Git
- Required Python packages

### 1. Clone the repository

```bash
git clone https://github.com/rohit-kumar-0801/YouTube-Analytics-AI-Chatbot.git

cd YouTube-Analytics-AI-Chatbot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API credentials

Configure your Gemini API key securely using Streamlit secrets.

Create `.streamlit/secrets.toml`:

```toml
GOOGLE_API_KEY = "API_Key"
```

Ensure that the application reads the key using the matching configuration name.

Never commit API keys or credentials to GitHub.

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Project Testing

The application has been tested for:

- Dataset loading and processing
- Top 5 channel ranking
- Category-wise distribution
- Total video and engagement metrics
- Natural-language chatbot questions
- Business performance report generation

## 🔮 Future Enhancements

- Advanced multi-agent architecture
- Retrieval-Augmented Generation (RAG)
- Machine learning-based video performance prediction
- Sentiment analysis of comments
- Automated PDF business reports
- Advanced competitor analysis
- Real-time YouTube Data API integration
## 📸 Project Screenshots

### 1. Top 5 YouTube Channels
![Top Channels](screenshots/top_channels.png)

### 2. Executive Summary
![Executive Summary](screenshots/executive_summary.png)

### 3. KPI Analysis
![KPI Analysis](screenshots/kpi_analysis.png)

### 4. Business Findings
![Business Findings](screenshots/business_findings.png)

### 5. Business Recommendations
![Recommendations](screenshots/recommendations.png)

## 👨‍💻 Author

** Dadi Rohit Kumar **

MBA – Business Analytics

B.Sc – Computer Science & Statistics

Interests: Data Analytics | Business Intelligence | Machine Learning | Generative AI

## 📌 Project Status

Core application developed, deployed, and tested.

**Disclaimer:** Revenue calculations are illustrative estimates based on assumed RPM values and do not represent actual YouTube earnings.
