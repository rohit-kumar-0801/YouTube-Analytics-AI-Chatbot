
import streamlit as st
import pandas as pd
import plotly.express as px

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

# Chatbot
st.divider()
st.header("AI Analytics Chatbot")

st.caption("Ask questions about the selected channel.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask about your YouTube channel...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    q = question.lower()

    if "views" in q:
        answer = f"Recorded views: {total_views:,}"
    if "how many videos" in q or "total videos" in q or "video count" in q:
        answer = f"Total videos: {total_videos:,}"

elif "views" in q:

    elif "likes" in q:
        answer = f"Total likes: {total_likes:,}"

    elif "comments" in q:
        answer = f"Total comments: {total_comments:,}"

    elif "engagement" in q:
        answer = f"Average engagement: {engagement:.2f}%"

    elif "video" in q and ("top" in q or "best" in q):
        best = channel_data.nlargest(1, "views").iloc[0]
        answer = (
            f"Top video: {best['title']}\n\n"
            f"Views: {best['views']:,}"
        )

    elif "income" in q or "revenue" in q:
        answer = (
            f"Illustrative revenue estimate: ₹{revenue:,.2f}\n\n"
            f"Assumed RPM: ₹{rpm:,.2f}. "
            "This is not actual YouTube income."
        )

    else:
        answer = (
            "Try asking about views, likes, comments, "
            "engagement, top video or estimated revenue."
        )

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)

st.caption("YouTube Analytics AI Assistant | Portfolio Project")
