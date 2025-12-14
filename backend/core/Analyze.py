# ---------------------------------------
# NetTruth
# CMPSC 462
# Performs analysis of source content
# ---------------------------------------

from transformers import pipeline

class Analyze():
    def __init__(self, md):
        self.metadata = md
        self.keywords = None
        self.sentiment = None

    def sentiment_analysis(self):
        analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
        
        self.sentiment = analyzer(self.metadata['content'])
        
        return self.sentiment
    
    def extract_keywords(self):
        return self.sentiment