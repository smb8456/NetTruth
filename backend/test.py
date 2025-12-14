from core.config import settings
from schemas.schemas import SourceCreate
from core.Scan import Scan


word = "hello"
source = SourceCreate(
    url="https://en.wikipedia.org/wiki/Bernie_Mac"
)
string_url = str(source.url)
print(f"The data tyoe is: {type(string_url)}")

scanner = Scan(string_url)
metadata = scanner.get_metadata()
        
#--> Update Source object
print(f"Title: {scanner.get_title()}")


"""
print(settings.DATABASE_URL)
print(settings.API_PREFIX)
print(settings.DEBUG)
print(settings.ALLOWED_ORIGINS)
"""