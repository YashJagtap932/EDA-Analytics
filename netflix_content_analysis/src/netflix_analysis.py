import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
df = pd.read_csv(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/data/netflix_titles 2.csv")
print("Original Dataset Shape: ", df.shape)
print("\nFirst 5 Rows: ")
print(df.head())
print("\nColumns Names: ")
print(df.columns.tolist())

print("\nDataset Info: ")
print(df.info())

print("\n Missing Values: ")
print(df.isnull().sum())

print("\nDuplicate Rows: ")
print(df.duplicated().sum())

text_columns = [
    "type", "title", "director", "cast", "country",
    "rating", "duration", "listed_in", "description",
    "date_added"
]

for column in text_columns:
    df[column] = df[column].replace(r"^\s*$", pd.NA, regex=True)

df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    format='mixed',
    errors='coerce'
)

df["date_added_year"] = df["date_added"].dt.year
df["date_added_month"] = df["date_added"].dt.month

df["duration_minutes"] = pd.to_numeric(
    df["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)

df["seasons"] = pd.to_numeric(
    df["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
).where(df["type"] == "TV Show")

Path("/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/data/processed").mkdir(parents=True, exist_ok=True)
df.to_csv(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/data/processed/netflix_cleaned.csv",
    index=True
)
print("\nCleaned Dataset Shape: ", df.shape)

Total_Titles = df["show_id"].nunique()
Total_Movies = (df["type"] == "Movie").sum()
Total_TV_shows = (df["type"] == "TV Show").sum()

unique_countries = df["country"].dropna().str.split(", ").explode().nunique()


print("\n========== NETFLIX KEY METRICS ==========")

print("Total titles:", Total_Titles)
print("Total movies:", Total_Movies)
print("Total TV shows:", Total_TV_shows)
print("Unique countries:", unique_countries)

print(
    "Movie percentage:",
    round(Total_Movies / Total_Titles * 100, 2), "%"
)

print(
    "TV show percentage:",
    round(Total_TV_shows / Total_Titles * 100, 2), "%"
)

# Movies vs TV shows
content_counts = df["type"].value_counts()

print("\nMovies vs TV Shows:")
print(content_counts)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=content_counts.index,
    y=content_counts.values
)

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.tight_layout()

plt.savefig(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/visualisations/content_types.png")
plt.close()


# Content Per Year
yearly_content = (
    df.groupby("date_added_year")
    .size()
    .dropna()
)

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=yearly_content.index,
    y=yearly_content.values,
    marker="o"
)

plt.title("Netflix Content Added by Year")
plt.xlabel("Year Added to Netflix")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/visualisations/content_added_by_year.png")
plt.close()


# Top 10 Countries

country_data = df.dropna(subset=["country"]).copy()

country_data["country"] = country_data["country"].str.split(", ")

country_data = country_data.explode("country")

top_countries = (
    country_data["country"]
    .value_counts()
    .head(10)
)

print("\nTop 10 Countries by Number of Titles:")
print(top_countries)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()

plt.savefig(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/visualisations/top_countries.png")
plt.close()

# Top 10 Genres

genre_data = df.dropna(subset=["listed_in"]).copy()

genre_data["listed_in"] = genre_data["listed_in"].str.split(", ")

genre_data = genre_data.explode("listed_in")

top_genres = (
    genre_data["listed_in"]
    .value_counts()
    .head(10)
)

print("\nTop 10 Genres:")
print(top_genres)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()

plt.savefig(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/visualisations/top_genres.png")
plt.close()


# Movie Duration Analysis

movies = df[df["type"] == "Movie"].copy()

movie_durations = movies["duration_minutes"].dropna()

print("\nMovie Duration Statistics:")
print(movie_durations.describe())

plt.figure(figsize=(10, 6))

sns.histplot(
    movie_durations,
    bins=30,
    kde=True
)

plt.title("Distribution of Netflix Movie Durations")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")
plt.tight_layout()

plt.savefig(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/visualisations/movie_durations.png")
plt.close()


# Content Rating

rating_counts = df["rating"].value_counts().head(10)

print("\nTop Content Ratings:")
print(rating_counts)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=rating_counts.values,
    y=rating_counts.index
)

plt.title("Netflix Content Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
plt.tight_layout()

plt.savefig(
    "/Users/yashjagtap/Desktop/ EDA-ANALYTICS/netflix_content_analysis/visualisations/content_ratings.png")
plt.close()


# summary

print("Total titles analysed:", Total_Titles)
print("Movies:", Total_Movies)
print("TV Shows:", Total_TV_shows)

print("\nVisualisations saved in the visualisations folder.")
print("Cleaned dataset saved in data/processed/")
