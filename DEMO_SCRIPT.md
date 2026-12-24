# Demo script: BBC News Sentiment

Video: [watch the video](https://sreechakra180.github.io/project-videos/bbc-news-classification/) (3:08, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Cleaning the text changed the mood | Thirty five percent of the sampled headlines were neutral. After one common cleaning step, it was forty one. The headlines were the same. |
| 0:09 | Is the news really so negative? | The news often feels negative. But is it, and does it change over time? |
| 0:14 | Is the news really so negative? | This script measures the feeling of more than thirty seven thousand BBC headlines. |
| 0:20 | What the headlines talk about | First, the words. Ukraine, England and the World Cup stand out. That fits the years of the data. |
| 0:28 | What it can do | These are the main features. 37,673 news items. Text cleaning and word clouds. |
| 0:37 | What it can do | Also: sentiment of titles and descriptions. Trend by month. |
| 0:42 | Architecture | The way is short: the news file is read, and the text is cleaned. |
| 0:47 | Architecture | Then Vader gives each text a score. It is a list of words with a feeling, so it needs no training. |
| 0:54 | Architecture | Charts show the result. |
| 0:56 | One run, step by step | Here is one run, step by step. Load the news file. Clean the text. |
| 1:03 | One run, step by step | Then: score the sentiment. Count and draw charts. |
| 1:08 | How the code is organised | The code has 3 main parts: script, data and charts. |
| 1:13 | How the code is organised | The best place to start reading is the first one. Its job: full analysis. |
| 1:19 | Cleaning | Common words are removed, but the word not is kept, because it turns a sentence around. |
| 1:24 | Cleaning | Then each word is cut to its stem. |
| 1:28 | Three groups | Scores close to zero count as neutral. The limits are the usual ones for Vader. |
| 1:33 | The result | Neutral is the largest group. But there are clearly more negative headlines than positive ones. |
| 1:40 | Through the years | Over time, the average stays a little below zero. The jumps at the start come from months with very few articles. |
| 1:47 | A check of the method | One step looked wrong to me, so I measured it. Vader does not know cut words. |
| 1:53 | A check of the method | With the original text, thirty five percent are neutral. After stemming, forty one percent. So some feeling is lost. |
| 2:02 | When is the news published? | The script also looks at the time of day. Most articles appear in the late evening, and very few at four in the morning. The times are in Greenwich time, so this is the British day. |
| 2:13 | Design choices | Why is it built this way? VADER needs no training data. |
| 2:18 | Design choices | Another choice: both titles and descriptions are scored. |
| 2:22 | Size and tools | It is built with Python, pandas, NLTK, VADER and WordCloud. |
| 2:28 | Size and tools | In total, it has about 216 lines of code in 4 files. There are no automated tests yet. |
| 2:36 | What a reviewer should know | The fix is easy: score the original headline, and clean the text only for the word cloud. |
| 2:42 | What a reviewer should know | Vader was made for social media, not for news. Check a hundred headlines by hand. |
| 2:48 | What a reviewer should know | And the folder says classification, but no topics are classified. |
| 2:53 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:58 | Run it yourself | Its status today: completed, full script run. |
| 3:03 | Closing card | The answer is: yes, a little negative, and quite stable. |

<!-- detailed-video:end -->
