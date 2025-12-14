# ---------------------------------------
# NetTruth
# CMPSC 462
# Takes all analyzed and compared data + creates a trust score
# ---------------------------------------

class Score:
    def __init__(self, analyzedData, researchData, compareReport):
        #store data coming from Scan, Analyze, Research, Compare
        self.analyzedData = analyzedData
        self.researchData = researchData
        self.compareReport = compareReport

        #trust score and label will be created later
        self.trustScore = 0
        self.rating = ""

    def calculateTrust(self):
        #starting point for the score (neutral)
        score = 50

        #bias penalty/bonus depending on the tone differences
        bias_items = self.compareReport.get("Bias Analysis", [])
        for _, result in bias_items:
            if "High" in result:
                score -= 10      #secondarymedias disagree a lot → trust goes down
            else:
                score += 5       #small differences → trust goes up

        #content overlap increases trust (similar secondarymedias → more credible)
        overlap = self.compareReport.get("Content Overlap (%)", 0)
        score += overlap * 0.2

        #penalize affiliations (political, companies, etc.)
        groups = self.researchData.get("affiliatedGroups", [])
        score -= len(groups) * 5

        #bound the score between 0 and 100 so it stays valid
        self.trustScore = max(0, min(100, int(score)))
        return self.trustScore

    def ratingLabel(self):
        #assigns a readable rating based on the trust score
        if self.trustScore >= 80:
            self.rating = "Trustworthy"
        elif self.trustScore >= 60:
            self.rating = "Mostly Trustworthy"
        elif self.trustScore >= 40:
            self.rating = "Uncertain / Mixed"
        elif self.trustScore >= 20:
            self.rating = "Untrustworthy"
        else:
            self.rating = "Dangerously Unreliable"

        return self.rating

    def scoreBreakdown(self):
        #returns a full summary of what contributed to the score
        return {
            "Final Score": self.trustScore,
            "Rating": self.rating,
            "Affiliated Groups": self.researchData.get("affiliatedGroups", []),
            "Overlap %": self.compareReport.get("Content Overlap (%)", 0)}
