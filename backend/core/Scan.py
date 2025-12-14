# ---------------------------------------
# NetTruth
# CMPSC 462
# Scrapes a source for relevant metadata utilizing fallback hiearchy
# ---------------------------------------

from bs4 import BeautifulSoup
import requests
import json

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

class Scan():
    def __init__(self, src):
        self.metadata = {
                        "URL": src,
                        "title": None,
                        "author": None,
                        "datePublished": None,
                        "description": None,
                        "publisher": None,
                        "content": "",
                        "image": None
                        }
        
        # Gets HTML response
        self.response = requests.get(src, headers=headers)
        
        # Formats webpage (HTML file)
        self.html = self.response.text
        
        # Creates BeautifulSoup (HTML Parser) instance
        self.soup = BeautifulSoup(self.html, "html.parser")
        
        for p in self.soup.find_all("p"):
            self.metadata['content'] += p.get_text(strip=True)

        #-- 1. JSON-LD / Schema.org (Vocabulary for JSON-LD)
        for script in self.soup.find_all("script", type="application/ld+json"):
            try:
                #-- Formats tag
                data = json.loads(script.string)
                if isinstance(data, list):
                    data = data[0]
                if "@type" in data and "Article" in data["@type"]:
                    self.metadata["title"] = self.metadata["title"] or data.get("headline")
                    self.metadata["author"] = self.metadata["author"] or (
                        data.get("author")[0]["name"] if isinstance(data.get("author"), list) else data.get("author", {}).get("name")
                    )
                    self.metadata["datePublished"] = self.metadata["datePublished"] or data.get("datePublished")
                    self.metadata["description"] = self.metadata["description"] or data.get("description")
                    self.metadata["publisher"] = data["publisher"]["name"] if data.get("publisher") else None
                    self.metadata["image"] = self.metadata["image"]["url"] if isinstance(data.get("image"), dict) else data.get("image")

            # Handles error in try block
            except Exception:
                continue
        
        #-- 2. Open Graph Tags   
        title = self.soup.find("meta", attrs={"property": "og:title"})
        self.metadata['title'] = title.get("content")

        #-- JSON formating comments
        #print(self.metadata['content'])
        #self.soup.find_all("script", type="application/ld+json")
        #data = json.loads(script.string)
        #print(json.dumps(data, indent=4))
        #print(data["publisher"]["name"])
        
    
    def get_title(self):
        return self.metadata['title']
    
    def get_author(self):
        return self.metadata['author']
    
    def get_description(self):
        return self.metadata['description']
    
    def get_publisher(self):
        return self.metadata['publisher']
    
    def get_date_published(self):
        return self.metadata['datePublished']
    
    def get_content(self):
        return self.metadata['content']
    
    def get_URL(self):
        return self.metadata['URL']
    
    def get_metadata(self):
        return self.metadata
    
    def get_JSON(self):
        #self.soup.find_all("script", type="application/ld+json")
        for script in self.soup.find_all("script", type="application/ld+json"):
            pass
        
        data = json.loads(script.string)
        print(json.dumps(data, indent=4))
        print(data["publisher"]["name"]) 