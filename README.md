# GTA VI REVIEW ANALYSIS

GTA VI Video Game of the Year (2026) Review Analysis Project. 
The dataset containing ratings and reviews was hosted on Kaggle.

The dataset structure consists of: platform, review ID, publication date, rating, and written review.

To work more quickly, I replaced each written review with a set of ratings associated with the score:
- From 0 to 5 = Disceet
- From 5 to 7 = Good
- From 7 to 9 = Promising
- From 9 to 10 = GOAT

The analysis focuses on defining the most voted and the least voted score, also including the average review combined with the average score.

It's all presented in a minimal Streamlit dashboard

## How it works:
1) **Open Visual studio code**
```bash
   pip install -r requirements.txt
```
2) **Clean and filter GTA VI CSV file**
```bash
   python etl.py
```
1) **Run the Streamlit dashbord**
```bash
   streamlit run app.py
```

Dataset from: https://www.kaggle.com