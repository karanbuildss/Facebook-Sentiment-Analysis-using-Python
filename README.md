# What is Sentiment Analysis?

Sentiment Analysis is one of the best modern branches of machine learning, which is mainly used to analyze the data in order to know one's own idea, nowadays it is used by many companies to their own feedback from customers.

# Why should we use Sentiment Analysis?

***Invaluable Marketing***,
***Identifying key emotional triggers***,
***Politics*** and
***Education***

## Installation
- NLTK -> used for understanding of human natural language

` pip install nltk `

- NumPy -> used for computational methods in python

` pip install numpy `

- Pandas -> used for data preprocessing and analysis

` pip install pandas `

- Matplotlib -> used for data visualization

` pip install matplotlib ` 


**Ways to fetch facebook comments**

- Facebook Graph API
- Direct download from facebook
- Downloading from another dataset provider sites

We have used the third method. We downloaded the dataset from Kaggle "Facebook Comment dataset"

--------------------------------------------------------------------

We have used VADER from NLTK

VADER is good because:
- Easy to use
- Fast
- Works without training
- Good for short social-media style text
- Understands some punctuation, capitalization, emojis, and words like "love", "hate", "great"

But its limitations are:
- It is rule based, not deeply intelligent
- It can misunderstand sarcasm
- It doesn't learn from CSV labels
- It may struggle with context
- It is mostly designed for general English sentiment, not specifically Facebook posts
- It gives posts, but it is not trained on our dataset

------------------------

# Future Improvements

This project can be improved by adding supervised machine learning models trained on the dataset. 
Planned models: 
- TF-IDF + Logistic Regression
- TF-IDF + Naive Bayes
- RoBERTa transformer model

A future web based version can include a model selection option where users can choose:
- VADER
- Logistic Regression
- Naive Bayes
- RoBERTa

# Conclusion
Till now this project demonstrates basic sentiment analysis of Facebook data using Python and NLTK VADER.