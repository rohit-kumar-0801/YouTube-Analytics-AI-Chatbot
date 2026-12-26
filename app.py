
import streamlit as st
import pandas as pd
import plotly.express as px
from google import genai
import time
from google.genai import errors

# Page configuration
st.set_page_config(
    page_title="YouTube Analytics AI Assistant",
    page_icon="▶️",
    layout="wide"
)

# Load dataset
DATA_PATH = "youtube_app_data.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# Prepare dataset for analytics
df["views"] = pd.to_numeric(df["views"], errors="coerce").fillna(0)
df["likes"] = pd.to_numeric(df["likes"], errors="coerce").fillna(0)
df["comment_count"] = pd.to_numeric(
    df["comment_count"], errors="coerce"
).fillna(0)

# Convert trending date and retain latest record per video
df["parsed_date"] = pd.to_datetime(
    df["trending_date"],
    format="%y.%d.%m",
    errors="coerce"
)

if df["parsed_date"].notna().any():
    analytics_df = (
        df.sort_values("parsed_date")
        .drop_duplicates("video_id", keep="last")
    )
else:
    analytics_df = df.drop_duplicates("video_id", keep="last")

# Dataset-level KPIs
dataset_total_videos = analytics_df["video_id"].nunique()
dataset_total_views = analytics_df["views"].sum()
dataset_total_likes = analytics_df["likes"].sum()
dataset_total_comments = analytics_df["comment_count"].sum()

engagement_rate = (
    (dataset_total_likes + dataset_total_comments)
    / dataset_total_views * 100
    if dataset_total_views > 0 else 0
)

# Top 5 channels
top_channels = (
    analytics_df.groupby("channel_title")["views"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

# Category distribution
category_distribution = (
    analytics_df["category_name"]
    .fillna("Unknown")
    .value_counts()
)

# Display results
st.subheader("Dataset Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Videos", f"{dataset_total_videos:,}")
col2.metric("Total Views", f"{dataset_total_views:,.0f}")
col3.metric("Total Likes", f"{dataset_total_likes:,.0f}")
col4.metric("Engagement Rate", f"{engagement_rate:.2f}%")
st.subheader("Top 5 Channels by Views")
st.bar_chart(top_channels)

st.subheader("Category-Wise Video Distribution")
st.bar_chart(category_distribution)

# Application title
st.title("▶️ YouTube Analytics AI Assistant")
st.caption("Analyze channel performance, engagement and content trends.")

# Sidebar
st.sidebar.header("Channel Selection")

channels = sorted(df["channel_title"].dropna().unique())

selected_channel = st.sidebar.selectbox(
    "Select YouTube Channel",
    channels
)

rpm = st.sidebar.number_input(
    "Assumed RPM (₹)",
    min_value=0.0,
    value=100.0
)

# Exact channel filtering
channel_data = df[
    df["channel_title"] == selected_channel
].copy()

# Dashboard heading
st.header(f"Channel: {selected_channel}")

# KPI metrics
total_views = int(channel_data["views"].sum())
total_likes = int(channel_data["likes"].sum())
total_comments = int(channel_data["comment_count"].sum())
total_videos = channel_data["video_id"].nunique()

engagement = (
    (total_likes + total_comments) / total_views * 100
    if total_views > 0 else 0
)

revenue = (total_views / 1000) * rpm

col1, col2, col3, col4 = st.columns(4)

col1.metric("Videos", f"{total_videos:,}")
col2.metric("Recorded Views", f"{total_views:,}")
col3.metric("Likes", f"{total_likes:,}")
col4.metric("Engagement", f"{engagement:.2f}%")

st.divider()

# Video analytics
st.subheader("Top 10 Videos by Views")

top_videos = channel_data.nlargest(10, "views")

fig = px.bar(
    top_videos.sort_values("views"),
    x="views",
    y="title",
    orientation="h",
    title="Video Performance"
)

st.plotly_chart(fig, use_container_width=True)

# Revenue estimation
st.subheader("Estimated Revenue")

st.metric(
    "Illustrative Revenue Estimate",
    f"₹{revenue:,.2f}"
)

st.caption(
    "Based on recorded dataset views and assumed RPM. "
    "This is not actual YouTube income."
)

# Engagement analysis
st.subheader("Engagement Analysis")

fig2 = px.scatter(
    channel_data,
    x="views",
    y="likes",
    hover_data=["title"],
    title="Views vs Likes"
)

st.plotly_chart(fig2, use_container_width=True)

# Content trends
st.subheader("Popular Content Categories")

if "category_name" in df.columns:
    category_data = (
        df.groupby("category_name")["views"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig3 = px.bar(
        category_data,
        x="category_name",
        y="views",
        title="Top Content Categories"
    )

    st.plotly_chart(fig3, use_container_width=True)

# Gemini AI Analytics Chatbot
st.divider()
st.header("🤖 Gemini AI Analytics Chatbot")
st.caption("Ask questions about your YouTube channel using Gemini AI.")

# Connect to Gemini
try:
    client = genai.Client(
        api_key=st.secrets["gemini"]["api_key"]
    )
    st.success("Gemini AI is ready!")

except Exception as e:
    st.error(f"Gemini connection error: {e}")
    st.stop()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Prepare top 5 channel information
top_channels = (
    analytics_df.groupby("channel_title")["views"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

channel_summary = "\n".join(
    f"{i}. {channel}: {views:,.0f} views"
    for i, (channel, views) in enumerate(top_channels.items(), 1)
)
# Prepare top 5 video information
top_videos = analytics_df.nlargest(5, "views")

video_summary = "\n".join(
    f"{i}. {row['title']} - Views: {row['views']:,.0f}"
    for i, (_, row) in enumerate(top_videos.iterrows(), 1)
)


# Channel context
channel_context = f"""
DATA SCOPE:
- Dataset-level analytics cover all unique videos.
- Selected-channel analytics cover only {selected_channel}.
- Category distribution and top channel rankings are dataset-level.
- Clearly distinguish these metrics in every report.

TOP 5 CHANNELS BY VIEWS:
{channel_summary}

You are a professional YouTube Analytics AI Assistant.

Answer the user's exact question using the
provided dataset information.

If asked for top 5 channels, display all five
channel names and their view counts.

Do not return total views alone when the user
asks for a channel ranking.

Use actual dataset values. Never invent results.

Selected Channel: {selected_channel}

CHANNEL PERFORMANCE:
Total Videos: {total_videos:,}
Total Views: {total_views:,}
Total Likes: {total_likes:,}
Total Comments: {total_comments:,}
Engagement Rate: {engagement:.2f}%
Estimated Revenue: ₹{revenue:,.2f}
Assumed RPM: ₹{rpm:,.2f}

TOP VIDEOS:
{video_summary}

YOUR TASK:
1. Answer questions using the supplied analytics.
2. Explain business insights clearly.
3. Recommend ways to improve channel performance.
4. Never invent statistics.
5. Explain revenue is illustrative, not actual income.
"""


# Chat input
question = st.chat_input(
    "Ask Gemini about your YouTube channel..."
)


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    prompt = f"""
    {channel_context}
    You are a YouTube Performance Analysis Agent.

Analyze the supplied channel data carefully.
Evaluate views, likes, comments, engagement rate, and video performance.
Identify the strongest and weakest performance indicators where the data allows.
Explain important findings in simple business language.
Give three practical recommendations to improve channel performance.

Answer clearly using the supplied channel analytics.
Do not invent statistics or assume missing data.
If the dataset contains only one video, clearly mention this limitation.

    User question: {question}

    Answer clearly using the supplied channel analytics.
    Do not invent statistics.
    """

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        
        q = question.lower()
        local_answers = []

        # 1. Top 5 channels
        if "top" in q and "channel" in q:
            result = "\n".join(
                f"{i}. {channel}: {views:,.0f} views"
                for i, (channel, views) in enumerate(
                    top_channels.items(), 1
                )
            )
            answer = "Top 5 YouTube Channels by Views:\n" + result

        # 2. Category distribution
        elif "category" in q:
            category_result = "\n".join(
                f"{category}: {count:,} videos"
                for category, count in category_distribution.items()
            )
            answer = (
                "Category-Wise Video Distribution:\n"
                + category_result
            )

        # 3. Total videos
        elif (
            "how many videos" in q
            or "total videos" in q
            or "number of videos" in q
        ):
            answer = f"Total Videos: {total_videos:,}"

        # 4. Engagement
        elif "engagement" in q:
            answer = f"Engagement Rate: {engagement:.2f}%"

        # 5. Revenue
        elif "revenue" in q or "income" in q:
            answer = (
                f"Estimated Revenue: ₹{revenue:,.2f} "
                "(illustrative estimate)"
            )

        # 6. Total views
        elif "view" in q:
            answer = f"Total Views: {total_views:,}"

        # 7. Total likes
        elif "like" in q:
            answer = f"Total Likes: {total_likes:,}"

        # 8. Total comments
        elif "comment" in q:
            answer = f"Total Comments: {total_comments:,}"

        # 9. Other questions - Gemini AI
        else:
            with st.spinner("Gemini is analyzing your data..."):
                answer = None

                for attempt in range(3):
                    try:
                        response = client.models.generate_content(
                            model="gemini-3.8-flash",
                            contents=prompt
                        )
                        answer = response.text or "No response received."
                        break

                    except Exception as e:
                        error_message = str(e)

                        if "503" in error_message and attempt < 2:
                            time.sleep(3 * (attempt + 1))
                            continue

                        answer = f"Gemini API error: {error_message}"
                        break

                if answer is None:
                    answer = "Please try again later."

        st.write(answer)


    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
