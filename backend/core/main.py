# ---------------------------------------
# NetTruth
# CMPSC 462
# Final project
# ---------------------------------------

from Scan import Scan
from Analyze import Analyze
from Compare import Compare
from Score import Score

#-- Score()
#-- Test case
print(f"Link One")
scan = Scan("https://en.wikipedia.org/wiki/Bernie_Mac")
#analyze = Analyze(scan.get_metadata())
#print(analyze.sentiment_analysis())

""" 
metadata = scan.get_metadata()
for key, value in metadata.items():
    print(f"Key: {key}, Value: {value}")
"""

#print(scan.get_content())


print(f"URL: '{scan.get_URL()}'")
print(f"Title: '{scan.get_title()}'")
print(f"Author: {scan.get_author()}")
print(f"Publisher: {scan.get_publisher()}")
print(f"Description: {scan.get_description()}")
print(f"Date Published: {scan.get_date_published()}")


#-- Analyze()
#-- Test case
analyze = Analyze(scan.get_metadata())
#print(f"The sentiment of the title of the source is: {analyze.sentiment_analysis()}.")

""" 
scanTwo = Scan("https://www.bbc.com/news/articles/c8r3v5mmyp8o")

print(f"\nInstance Three")
scanThree = Scan("https://www.cbsnews.com/news/trump-marjorie-taylor-greene-60-minutes-interview/")

print(f"\nInstance Four")
scanFour = Scan("https://www.nbcnews.com/world/japan/japan-earthquake-tsunami-hokkaido-meteorological-agency-rcna248007")

print(f"\nInstance Five")
scanFive = Scan("https://en.wikipedia.org/wiki/Bernie_Mac")

"""

""" 
print(f"Title: '{scanOne.getTitle()}'")
print(f"Author: {scanOne.getAuthor()}")
print(f"Publisher: {scanOne.getPublisher()}")
print(f"Description: {scanOne.getDescription()}")
print(f"Date Published: {scanOne.getDatePublished()}")
"""

""" 
#-- Compare() & Score()
#-- Test cases
primary_media= {
    "title": "Main Article",
    "keywords": ["election", "policy", "economy"],
    "sentiment": 5
}

secondarymediaA = {
    "title": "Similar A",
    "keywords": ["policy", "economy"],
    "sentiment": 3
}

secondarymediaB = {
    "title": "Similar B",
    "keywords": ["sports"],
    "sentiment": 9
}

all_sources = [primary_media, secondarymediaA, secondarymediaB]

research_data = {
    "affiliatedGroups": ["Political PAC", "CompanyX"]
}

analyzed_data = {
    "topic": "Politics",
    "sentiment": 5,
    "keywords": ["election", "policy", "economy"]
}

#Compare class test
comp = Compare(primary_media)
comp.findSimilarsecondarymedias(all_sources)
comp.calculateOverlap()
report = comp.generateComparisonReport()

print("Comparison Report:")
print(report)


#Score class test
score = Score(analyzed_data, research_data, report)
score.calculateTrust()
score.ratingLabel()

print("\nScore Breakdown:")
print(score.scoreBreakdown())
"""