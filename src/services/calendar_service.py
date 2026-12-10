import requests
from datetime import date, datetime
from icalendar import Calendar 
from core.dataclass.assessment import Assessment

ASSESSMENT_KEY_IDENTIFICATION_WORDS = ["Milestone","test", "exam","assessment","major","essay","project","presentation","report"]



#

def fetch_feed(url: str):
    url = url.replace("webcal://", "https://")
    response = requests.get(url, timeout=10)
    return response.text

def parse_assessments(ics_text: str, course: str):
    calendar = Calendar.from_ical(ics_text)
    assessments = []

    for event in calendar.walk("VEVENT"):
        title = str(event.get("SUMMARY"))
        due = event.get("DTSTART").dt

        if isinstance(due, datetime):
            due = due.date()

        if _is_assessment(title) and due >= date.today():
            assessments.append(Assessment(title, course, due))

    return assessments

def _is_assessment(title: str): #priv
    for word in ASSESSMENT_KEY_IDENTIFICATION_WORDS:
        if word in title.lower():
            return True
    return False
 