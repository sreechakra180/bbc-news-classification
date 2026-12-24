# BBC News Sentiment

Measures how positive or negative news headlines are over time.

<!-- demo:start -->
[![Watch the demo of BBC News Sentiment](https://sreechakra180.github.io/project-videos/bbc-news-classification/thumb.jpg)](https://sreechakra180.github.io/project-videos/bbc-news-classification/)

**[Watch the video](https://sreechakra180.github.io/project-videos/bbc-news-classification/)** (3:08, AI voice) · [Google Drive](https://drive.google.com/file/d/1YNFHl8u7WZzXEEN_gMhzV7IX8Yr7LOQi/view) · **[MP4 file](https://sreechakra180.github.io/project-videos/bbc-news-classification/video.mp4)** · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - full script run
<!-- demo:end -->

## The problem

News often feels negative. Is it really, and does it change over time?

## What it does

- 37,673 news items
- Text cleaning and word clouds
- Sentiment of titles and descriptions
- Trend by month

## How it works

```mermaid
flowchart LR
    n00["News file<br/>bbc_news.csv"]
    n10["Cleaning<br/>Stop words, stemming"]
    n20["VADER<br/>Sentiment score"]
    n30["Charts<br/>Words, hours, trend"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
```

| Part | Where | What it does |
|---|---|---|
| Script | `BBC_News_Code.py` | Full analysis |
| Data | `bbc_news.csv` | Titles, dates, descriptions |
| Charts | `outputs/` | Charts saved from a full run |

## Design decisions

- VADER needs no training data
- Both titles and descriptions are scored

## Run it

```
pip install pandas nltk vaderSentiment wordcloud seaborn plotly keras
python BBC_News_Code.py
```

## Built with

Python, pandas, NLTK, VADER, WordCloud, Matplotlib

## Known limits

- Sentiment is scored after stemming, which hides some words from VADER
- The folder name says classification, but no topic classifier is trained
