import os
import requests
from dotenv import load_dotenv
load_dotenv()

CALENDLY_API_KEY = os.getenv("CALENDLY_API_KEY")

class ScheduleEvent:

    def __init__(self,email,start_time, end_time,event_type_url):
        self.headers = {
            "Authorization": f"Bearer {CALENDLY_API_KEY}",
            "Content-Type": "application/json"
        }
        self.email = email
        self.start_time = start_time
        self.end_time = end_time
        self.event_type_url = event_type_url
        self.organization = ""
        self.event_type = ""

    def get_user_request(self):
        url = "https://api.calendly.com/users/me"
        response = requests.get(url,headers=self.headers)
        return response.json()
    
    def get_organization(self):
        data = self.get_user_request()
        self.organization = data.get("resource").get("current_organization")
        self.event_type_url = data.get("resource").get("uri")

    def scheduling_link(self):
        url = f"https://api.calendly.com/event_types?user={self.event_type_url}"
        payload = {
            "max_event_count": 1,
            "owner": self.event_type_url,
            "owner_type": "EventType",
            "redirect_url": "https://yourapp.com/thank-you"
        }
        response = requests.get(url,headers=self.headers , json = payload)
        return response.json()
    
    

