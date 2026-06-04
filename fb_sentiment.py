import time
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import nltk
import io
import unicodedata
import re
import string
from numpy import linalg
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.tokenize import PunktSentenceTokenizer
from nltk.corpus import webtext
from nltk.stem.porter import PorterStemmer
from nltk.stem.wordnet import WordNetLemmatizer

df = pd.read_csv('fb_sentiment.csv', encoding ='ISO-8859-2')

sid = SentimentIntensityAnalyzer()

for post in df['FBPost']:
    post = str(post)

    print(post)

    words = word_tokenize(post)
    sentences = sent_tokenize(post)
    print("Words:", words)
    print("Sentences:", sentences)

    scores = sid.polarity_scores(post)

    for key in sorted(scores):
        print('{0}: {1},'.format(key,scores[key]), end='')
    print('\n')
