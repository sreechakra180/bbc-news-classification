# BBC news NLP Sequential Classifier

An end-to-end natural language processing pipeline and sequential deep learning classifier for multi-class document categorization.

# Overview
Parsing and categorizing large flows of textual news feeds is computationally expensive for editorial teams. Standard keyword matching is too fragile to capture context. `BBC News Classifier` implements a deep learning pipeline that preprocesses raw documents, extracts sentiment values, models word frequencies, and trains a sequential neural network (Keras) to classify documents into categorical classes (e.g., tech, business, politics), illustrating document intelligence processing at scale.

# Core Engineering Highlights
* **Multi-Stage Text Preprocessing**: Integrates regex token cleaning, stopword removal, and word stemming via NLTK (PorterStemmer).
* **VADER Sentiment Indexing**: Calculates sentiment polarity scores for text segments, injecting behavioral metrics into the feature pipeline.
* **Sequential Neural Network**: Implements a Keras-based deep neural network with multiple dense layers optimized for multi-class classification.
* **Exploratory Data Visualizations**: Generates word clouds and data distribution grids using Seaborn and Plotly.

# What Makes This Project Different
This pipeline combines lexical NLP techniques (stemming, tokenizing) with emotional sentiment profiling (VADER) and sequential deep learning models (Keras). By feeding structured text characteristics and sentiment dimensions into a deep neural net, the model learns complex vocabulary patterns, making it highly robust against shifts in writing style compared to basic Naive Bayes models.

# System Architecture
```mermaid
graph TD
    Raw[Raw CSV News Data] --> |Regex Clean| Token[NLTK Tokenizer]
    Token --> |Stemming| Stem[Porter Stemmer]
    Stem --> |TF-IDF / Frequency| Vector[Feature Vectors]
    Raw --> |VADER Analyzer| Sentiment[Sentiment Scores]
    Vector & Sentiment --> |Input Layer| Keras[Keras Sequential DNN]
    Keras --> |Softmax Output| Prediction[Document Category]
```
* **ETL Pipeline**: Extracts raw CSV news articles, running tokenization and stemming.
* **Feature Engineering**: Combines numerical sentiment vectors with text vocabulary frequencies.
* **Deep Learning Classifier**: Multi-layer Sequential network classifying content into target fields.

# Tech Stack & Engineering Rationale
* **Keras / TensorFlow** -> Efficient computation of multi-class dense network layers.
* **NLTK** -> Specialized, production-tested text tokenization and stemming libraries.
* **VaderSentiment** -> Fast, rule-based sentiment extraction requiring zero GPU overhead.
* **Plotly & Seaborn** -> Dynamic, interactive exploratory data charts.

# Engineering Challenges Solved
* **Dimensionality Explosion & Sparse Vectors**: High-vocabulary datasets result in extremely sparse matrices that slow down neural network training. The pipeline implements strict token pruning (filtering stopwords and stemming word roots) before vector transformation, reducing input features to a dense, computationally efficient matrix.

# Future Expansion
* **BERT Embeddings Integration**: Replace TF-IDF/word frequency layers with high-dimensional contextual embeddings from BERT.
* **API Inference Service**: Wrap the model in an asynchronous FastAPI server for real-time categorizations.
* **Model Versioning**: Implement MLflow to version datasets, parameters, and model weights.

# Developer Notes
This project was designed to test the combination of deep neural architectures and semantic feature extraction. The pipeline evolved through multiple iterations, testing different hidden layer configurations and dropout rates to prevent overfitting on the training news dataset.
