import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.title("🎬 Netflix Data Storytelling App")

st.write(
    "A data storytelling application that explores Netflix Movies and TV Shows."
)
df = pd.read_csv("archive (2).zip")
st.header("📖 Dataset Introduction")

st.write("""
This dataset contains information about Netflix Movies and TV Shows.

It includes:
- Content Type
- Country
- Rating
- Release Year
- Genres
- Directors
""")
st.subheader("Dataset Preview")

st.dataframe(df.head())
st.header("📊 Exploratory Data Analysis")
st.write("Dataset Shape:", df.shape)
st.subheader("Missing Values")

st.write(df.isnull().sum())
st.subheader("Duplicate Records")

st.write(df.duplicated().sum())
st.header("🎥 Movies vs TV Shows")
type_counts = df["type"].value_counts()

fig, ax = plt.subplots()

ax.pie(
    type_counts,
    labels=type_counts.index,
    autopct="%1.1f%%"
)

st.pyplot(fig)

st.success(
    "Insight: Movies make up a larger portion of Netflix content than TV Shows."
)
st.header("🌍 Top Countries")
country_counts = df["country"].value_counts().head(10)

fig, ax = plt.subplots()

ax.bar(
    country_counts.index,
    country_counts.values
)

plt.xticks(rotation=90)

st.pyplot(fig)
st.success(
    "Insight: A small number of countries contribute most Netflix titles."
)
st.header("📈 Content Growth Over Time")
year_counts = df["release_year"].value_counts().sort_index()

fig, ax = plt.subplots()

ax.plot(
    year_counts.index,
    year_counts.values
)

st.pyplot(fig)
st.success(
    "Insight: Netflix content production accelerated significantly after 2015."
)
st.header("⭐ Ratings Distribution")
rating_counts = df["rating"].value_counts()

fig, ax = plt.subplots()

ax.bar(
    rating_counts.index,
    rating_counts.values
)

plt.xticks(rotation=90)

st.pyplot(fig)
st.success(
    "Insight: Mature audience ratings appear most frequently."
)
st.header("💡 Insights and Findings")
st.write("""
1. Movies dominate Netflix content.

2. A few countries contribute the majority of titles.

3. Content production grew rapidly after 2015.

4. Mature audience content is highly prevalent.

5. Genre diversity is one of Netflix's strengths.
""")
st.header("🎯 Recommendations")
st.write("""
- Expand regional content production.
- Increase TV Show offerings.
- Continue investing in diverse genres.
- Focus on emerging content markets.
""")
st.header("✅ Conclusion")
st.write("""
Netflix has developed a diverse and rapidly growing content library.

The analysis shows strong global reach, increasing content production,
and a dominant movie catalog.

Future growth can be achieved through regional expansion and
greater genre diversification.
""")