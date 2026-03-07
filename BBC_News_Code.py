# Cell 1
#Essentails
import numpy as np
import pandas as pd

#Visulization
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import plotly.express as ex
from wordcloud import WordCloud

#Modeling
import re
import nltk
#nltk.download('stopwords')
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from keras.models import Sequential
from keras.layers import Dense

#Misc
import random
import warnings
warnings.filterwarnings('ignore')

# Cell 2
news_df = pd.read_csv('bbc_news.csv')

# Cell 3
news_df.head() # First 5 rows

# Cell 4
news_df.tail() # Last 5 rows

# Cell 5
news_df.info()

# Cell 6
news_df['pubDate'] = pd.to_datetime(news_df['pubDate'], errors='coerce')

# Cell 7
news_df.isnull().sum()

# Cell 8
news_df.describe()

# Cell 9
# Check for duplicates across all columns
duplicated = news_df.duplicated()

# Print the number of duplicated instances
print("Number of duplicated instances:", duplicated.sum())

# Print the duplicated instances
news_df[duplicated]

# Cell 10
def show_wordcloud(data, mask=None, title=""):
    text = " ".join(t for t in data.dropna())
    all_stopwords = set(stopwords.words('english'))  # Load stopwords
    all_stopwords.remove('not')  # Remove 'not' from stopwords
    wordcloud = WordCloud(stopwords=all_stopwords, scale=4, max_font_size=50, max_words=500,mask=mask, background_color="Black").generate(text)
    fig = plt.figure(1, figsize=(16,16))
    plt.axis('off')
    fig.suptitle(title, fontsize=20)
    fig.subplots_adjust(top=2.3)
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.show()

# Cell 11
show_wordcloud(news_df['title'], title = 'WordCloud for Titles', mask = None)

# Cell 12

show_wordcloud(news_df['description'], title = 'WordCloud for Description', mask = None)

# Cell 13
# Calculate lengths
news_df['title_length'] = news_df['title'].apply(len)
news_df['description_length'] = news_df['description'].apply(len)

# Extract date and time from pubDate
news_df['pubDate'] = pd.to_datetime(news_df['pubDate'], format='%a, %d %b %Y %H:%M:%S GMT')
news_df['hour'] = news_df['pubDate'].dt.hour

# Plot histograms
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.hist(news_df['title_length'], bins=10, color='lightcoral', edgecolor='black')
plt.xlabel('Title Length')
plt.ylabel('Frequency')
plt.title('Histogram of Title Lengths')

plt.subplot(1, 2, 2)
plt.hist(news_df['description_length'], bins=10, color='lightblue', edgecolor='black')
plt.xlabel('Description Length')
plt.ylabel('Frequency')
plt.title('Histogram of Description Lengths')

plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 6))
plt.hist(news_df['hour'], bins=24, color='lightgreen', edgecolor='black')
plt.xlabel('Hour of the Day')
plt.ylabel('Frequency')
plt.title('Histogram of Publication Times')
plt.show()

# Cell 14
def clean_text(news_df, columns_to_clean=['title', 'description']):
    """
    Cleans the text in the specified columns of a DataFrame by performing:
    1. Lowercasing
    2. Removing non-alphabetic characters
    3. Removing stopwords (except 'not')
    4. Applying stemming

    Parameters:
    news_df (pd.DataFrame): The DataFrame containing the text data.
    columns_to_clean (list): List of column names to clean.

    Returns:
    cleaned_data (dict): A dictionary containing the cleaned text for each specified column.
    """

    # Initialize a dictionary to store the cleaned text
    cleaned_data = {col: [] for col in columns_to_clean}

    # Initialize the Porter Stemmer
    ps = PorterStemmer()

    # Load stopwords and remove 'not' to preserve negations in sentiment analysis
    all_stopwords = set(stopwords.words('english'))
    all_stopwords.remove('not')

    # Iterate through each row in the DataFrame
    for i in range(len(news_df)):
        for col in columns_to_clean:
            # Step 1: Remove non-alphabetical characters and convert to lowercase
            text = re.sub(r'[^a-zA-Z]', ' ', news_df[col][i])
            text = text.lower()

            # Step 2: Tokenize (split the text into individual words)
            tokens = text.split()

            # Step 3: Remove stopwords and apply stemming
            cleaned_tokens = [ps.stem(word) for word in tokens if word not in all_stopwords]

            # Step 4: Join the cleaned tokens back into a single string
            cleaned_text = ' '.join(cleaned_tokens)

            # Append the cleaned text to the respective column in the dictionary
            cleaned_data[col].append(cleaned_text)

    # Return the dictionary with cleaned text data
    return cleaned_data

# Cell 15
cleaned_data = clean_text(news_df)

# Cell 16
def show_random_sample(news_df, cleaned_data):
    """
    Displays a random sample of the text before and after cleaning.

    Parameters:
    news_df (pd.DataFrame): The original DataFrame with the text data.
    cleaned_data (dict): The cleaned text data.
    """
    # Choose a random index
    random_idx = random.randint(0, len(news_df) - 1)

    # Display original and cleaned text
    print(f"Original Title: {news_df['title'][random_idx]}")
    print(f"Cleaned Title: {cleaned_data['title'][random_idx]}\n")
    print(f"Original Description: {news_df['description'][random_idx]}")
    print(f"Cleaned Description: {cleaned_data['description'][random_idx]}")

# Example usage:
show_random_sample(news_df, cleaned_data)

# Cell 17
news_df['title'] = cleaned_data['title']
news_df['description'] = cleaned_data['description']

# Cell 18
# Initialize the VADER sentiment intensity analyzer
analyzer = SentimentIntensityAnalyzer()

# Apply sentiment analysis on 'title' and 'description' columns
news_df['sentiment_title_score'] = news_df['title'].apply(lambda x: analyzer.polarity_scores(x)['compound'])
news_df['sentiment_description_score'] = news_df['description'].apply(lambda x: analyzer.polarity_scores(x)['compound'])

# Function to classify sentiment based on compound score
def classify_sentiment(compound_score):
    if compound_score > 0.05:
        return 'Positive'
    elif compound_score < -0.05:
        return 'Negative'
    else:
        return 'Neutral'

# Apply the classification function to both title and description sentiment scores
news_df['sentiment_title'] = news_df['sentiment_title_score'].apply(classify_sentiment)
news_df['sentiment_description'] = news_df['sentiment_description_score'].apply(classify_sentiment)

# Cell 19
news_df.head(3)

# Cell 20
# Count the number of each sentiment type for titles and descriptions
title_sentiment_distribution = news_df['sentiment_title'].value_counts()
description_sentiment_distribution = news_df['sentiment_description'].value_counts()

print("Title Sentiment Distribution:")
print(title_sentiment_distribution)

print("\nDescription Sentiment Distribution:")
print(description_sentiment_distribution)

# Cell 21
# Plot sentiment distribution for titles
plt.figure(figsize=(12, 6))
sns.countplot(x='sentiment_title', data=news_df, palette='viridis')
plt.title('Sentiment Distribution in Titles')
plt.show();

# Plot sentiment distribution for descriptions
plt.figure(figsize=(12, 6))
sns.countplot(x='sentiment_description', data=news_df, palette='viridis')
plt.title('Sentiment Distribution in Descriptions')
plt.show();

# Cell 22
# Compute correlation between title and description sentiments
correlation = news_df[['sentiment_title_score', 'sentiment_description_score']].corr().iloc[0, 1]
print(f"Correlation between title and description sentiments: {correlation:.2f}")

# Cell 23
# Ensure 'pubDate' is in datetime format
news_df['pubDate'] = pd.to_datetime(news_df['pubDate'])

# Extract year and month for analysis
news_df['year_month'] = news_df['pubDate'].dt.to_period('M')

# Filter data to start from January 2022
start_date = '2022-01'
filtered_df = news_df[news_df['year_month'] >= start_date]

# Convert 'year_month' to datetime for plotting
filtered_df['year_month'] = filtered_df['year_month'].dt.to_timestamp()

# Average sentiment score by month
monthly_sentiment = filtered_df.groupby('year_month')['sentiment_title_score'].mean()

# Plot the average sentiment score over time
plt.figure(figsize=(12, 6))
plt.plot(monthly_sentiment.index, monthly_sentiment.values, marker='o', linestyle='-')

# Format the X-axis to show all month names
plt.gca().xaxis.set_major_locator(mdates.MonthLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))

plt.title('Average Title Sentiment Score Over Time')
plt.xlabel('Month')
plt.ylabel('Average Sentiment Score')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Cell 24
# Save the DataFrame with sentiment analysis results
news_df.to_csv('news_sentiment_analysis.csv', index=False)

