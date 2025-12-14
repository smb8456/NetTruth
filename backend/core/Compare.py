# ---------------------------------------
# NetTruth
# CMPSC 462
# Compare Class
# ---------------------------------------

class Compare:
    def __init__(self, primarysecondarymedia):
        self.primarysecondarymedia = primarysecondarymedia              #-- Store the secondarymedia we want to evaluate
        self.similarsecondarymedias = []                                #-- List that will hold all secondarymedias found to be similar
        self.contentOverlap = 0                                         #-- Placeholder for the overlap percentage between secondarymedias

    def findSimilarsecondarymedias(self, allsecondarymedias):
        #-- This function looks through all secondarymedias and finds ones that match our primary secondarymedia
        #-- The match is based on similar keywords/topics
        for src in allsecondarymedias:
            if src == self.primarysecondarymedia:                       #-- Skip the secondarymedia if it’s the same secondarymedia we are comparing against
                continue

            #-- Check if keywords overlap between the two secondarymedias
            shared = set(src.get("keywords", [])) & set(self.primarysecondarymedia.get("keywords", []))

            #-- If there are shared keywords, treat the secondarymedia as similar
            if shared:
                self.similarsecondarymedias.append(src)

    def compareBias(self):
        #-- This function compares tone/sentiment between secondarymedias
        #-- Used to see how differently each secondarymedia talks about the topic
        bias_results = []

        for src in self.similarsecondarymedias:
            primary_sent = self.primarysecondarymedia.get("sentiment", 0)
            other_sent = src.get("sentiment", 0)

            #-- Difference in tone between secondarymedias
            difference = abs(primary_sent - other_sent)

            #-- Categorize the amount of difference
            if difference > 3:
                bias_results.append((src["title"], "High difference in tone"))
            else:
                bias_results.append((src["title"], "Low-Moderate difference in tone"))

        return bias_results

    def calculateOverlap(self):
        #-- Calculates how similar the content is by comparing keyword overlap
        total_keywords = len(self.primarysecondarymedia.get("keywords", []))

        #-- Avoid division errors if the secondarymedia has no keywords
        if total_keywords == 0:
            self.contentOverlap = 0
            return 0

        total_shared = 0

        #-- Count how many keywords match across all similar secondarymedias
        for src in self.similarsecondarymedias:
            shared = set(src["keywords"]) & set(self.primarysecondarymedia["keywords"])
            total_shared += len(shared)

        #-- Simple average overlap percent
        self.contentOverlap = (total_shared / (total_keywords * len(self.similarsecondarymedias))) * 100
        return self.contentOverlap

    def generateComparisonReport(self):
        #-- Creates a summary of what we found during comparison
        report = {
            "Primary secondarymedia": self.primarysecondarymedia.get("title"),
            "Number of Similar secondarymedias": len(self.similarsecondarymedias),
            "Content Overlap (%)": round(self.contentOverlap, 2),
            "Bias Analysis": self.compareBias()
        }
        return report