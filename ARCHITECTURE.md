# Architecture: BBC News Sentiment

## Overview

News often feels negative. Is it really, and does it change over time? Measures how positive or negative news headlines are over time.

## Diagram

```mermaid
flowchart LR
  n0["News file<br/><small>bbc_news.csv</small>"]
  n1["Cleaning<br/><small>Stop words, stemming</small>"]
  n2["VADER<br/><small>Sentiment score</small>"]
  n3["Charts<br/><small>Words, hours, trend</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Script | `BBC_News_Code.py` | Full analysis |
| Data | `bbc_news.csv` | Titles, dates, descriptions |
| Charts | `outputs/` | Charts saved from a full run |

## Data flow

1. Load the news file
2. Clean the text
3. Score the sentiment
4. Count and draw charts

## Key design decisions

- VADER needs no training data
- Both titles and descriptions are scored

## Limitations and current status

**Status:** Completed - full script run

- Sentiment is scored after stemming, which hides some words from VADER
- The folder name says classification, but no topic classifier is trained
- In a sample of 6,000 titles, stemming before scoring raised the neutral share from 34.9% to 40.9%, so some feeling is lost: score the original text
