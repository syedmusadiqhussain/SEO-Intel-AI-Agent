import requests
import os
from dotenv import load_dotenv

load_dotenv()

class SerperClient:
    def __init__(self):
        self.api_key = os.getenv('SERPER_API_KEY')
        self.base_url = os.getenv('SERPER_BASE_URL', 'https://google.serper.dev/search')

    def search(self, query, options=None):
        if options is None:
            options = {}

        payload = {
            'q': query,
            **options
        }

        headers = {
            'X-API-KEY': self.api_key,
            'Content-Type': 'application/json'
        }

        try:
            response = requests.post(self.base_url, json=payload, headers=headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Serper API error: {e}")
            return None

    def get_organic_results(self, query, num=10):
        data = self.search(query, {'num': num})
        if data:
            return data.get('organic', [])
        return []

    def get_keyword_data(self, query):
        data = self.search(query)
        if data:
            return {
                'organic': data.get('organic', []),
                'answer_box': data.get('answerBox'),
                'people_also_ask': data.get('peopleAlsoAsk', []),
                'related_searches': data.get('relatedSearches', [])
            }
        return {}
