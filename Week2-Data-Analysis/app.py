import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("data/archive/cleaned_students.csv")

# Dashboard Title
st.title("📊 Student Performance Dashboard")

st.markdown("Analyze student performance using interactive filters and visualizations.")

# Sidebar Filters
st.sidebar.header("Filters")

gender_filter = st.sidebar.selectbox(
    "Select Gender",
    ["All"] + sorted(df["gender"].unique().tolist())
)

if gender_filter == "All":
    filtered_df = df
else:
    filtered_df = df[df["gender"] == gender_filter]

# Dataset Preview
st.header("Dataset Preview")
st.dataframe(filtered_df)

# Statistical Summary
st.header("Statistical Summary")
st.write(filtered_df.describe())

# Average Scores
st.header("Average Scores")

avg_scores = filtered_df[
    ["math_score", "reading_score", "writing_score"]
].mean()

fig1, ax1 = plt.subplots()
avg_scores.plot(kind="bar", ax=ax1)

ax1.set_title("Average Scores by Subject")
ax1.set_ylabel("Score")

st.pyplot(fig1)

# Histogram
st.header("Math Score Distribution")

fig2, ax2 = plt.subplots()

ax2.hist(filtered_df["math_score"], bins=10)

ax2.set_title("Math Score Distribution")
ax2.set_xlabel("Math Score")
ax2.set_ylabel("Frequency")

st.pyplot(fig2)

# Gender Distribution
st.header("Gender Distribution")

gender_counts = filtered_df["gender"].value_counts()

fig3, ax3 = plt.subplots()

ax3.pie(
    gender_counts,
    labels=gender_counts.index,
    autopct="%1.1f%%"
)

ax3.set_title("Gender Distribution")

st.pyplot(fig3)

# Correlation Heatmap
st.header("Correlation Heatmap")

fig4, ax4 = plt.subplots()

sns.heatmap(
    filtered_df[
        ["math_score", "reading_score", "writing_score"]
    ].corr(),
    annot=True,
    cmap="Blues",
    ax=ax4
)

st.pyplot(fig4)

# Top Performers
st.header("Top 10 Students by Math Score")

top_students = filtered_df.sort_values(
    by="math_score",
    ascending=False
).head(10)

st.dataframe(top_students)