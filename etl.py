import pandas as pd
import os
from pathlib import Path

# Start of ETL pipeline for data cleansing
def extract():
    conn_path = Path(__file__).resolve().parent/"data"
    reviews = pd.read_csv(conn_path/"gta6_reviews.csv", sep=";", encoding="latin1")
    return reviews

def missing_values(df, subset):
    df = df.dropna(subset=subset)
    return df

def remove_duplicates(df, subset):
    df = df.drop_duplicates(subset=subset, keep="first")
    return df

def create_index(df, column):
    df[column] = df[column].str.replace('mc-profile-', '', regex=False)
    df['player_id'] = pd.factorize(df['review_id']) [0] + 1
    df = df.drop(columns=[column])
    return df
# score == 10: goat, score <= 9 && score >=7: promising, score == 6: good, score <= 5 && score >= 3: discreet, score <= 2: bad 
def map_rating(df, review_text):
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    rating_strings = [-1, 5.99, 6.99, 8.99, 10]
    labels = ["discreet", "good", "promising", "goat"]

    df["review_text"] = pd.cut(df["score"], bins=rating_strings, labels=labels)
    df = df.rename(columns={review_text:"rating"})
    return df

def convert_to_int(df, column):
    df[column] = pd.to_numeric(df[column], errors="coerce").astype("int64")
    return df

def main():

    print("Extraction started")

    reviews = extract()

    print("Extraction completed")

    print("Cleaning process...")

    reviews = missing_values(reviews , ["review_id", "score"])

    reviews = remove_duplicates(reviews, ["review_id"])

    reviews = create_index(reviews, "review_id")

    reviews = map_rating(reviews, "review_text")

    reviews = convert_to_int(reviews, "score")

    reviews = reviews[["player_id", "platform", "rating", "score", "published_date"]]

    reviews = reviews.set_index("player_id")

    reviews = reviews.reset_index(drop=True)

    reviews.index = pd.RangeIndex(start=1, stop=len(reviews) + 1)

    print("Cleaning process completed.")

    #print(reviews.head(10))

    print("DataFrame ready!. ")

    # Save DataFrame reviews to disk in Parquet format, without writing the numeric row index
    reviews.to_parquet("dati_gta6_puliti.parquet", index=False)

if __name__ ==  "__main__":
    main()

