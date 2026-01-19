import requests
import os
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

class BrowserlessClient:
    def __init__(self):
        self.api_key = os.getenv('BROWSERLESS_API_KEY')
        self.base_url = os.getenv('BROWSERLESS_BASE_URL', 'https://chrome.browserless.io')

    def get_page_content(self, url):
        endpoint = f"{self.base_url}/content?token={self.api_key}"

        try:
            response = requests.post(endpoint, json={
                'url': url,
                'waitFor': 2000,  # Wait 2 seconds for page load
                'rejectResourceTypes': ['image', 'stylesheet', 'font']  # Speed up by rejecting non-essential resources
            })

            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Browserless API error: {e}")
            return None

    def scrape_page_data(self, url):
        html_content = self.get_page_content(url)
        if not html_content:
            return None

        soup = BeautifulSoup(html_content, 'html.parser')

        # Extract SEO-relevant data
        data = {
            'title': self._get_title(soup),
            'meta_description': self._get_meta_description(soup),
            'meta_keywords': self._get_meta_keywords(soup),
            'h1_tags': self._get_h1_tags(soup),
            'h2_tags': self._get_h2_tags(soup),
            'canonical_url': self._get_canonical_url(soup),
            'schema_markup': self._get_schema_markup(soup),
            'internal_links': self._get_internal_links(soup, url),
            'external_links': self._get_external_links(soup, url),
            'word_count': self._get_word_count(soup),
            'images_alt_text': self._get_images_alt_text(soup)
        }

        return data

    def _get_title(self, soup):
        title_tag = soup.find('title')
        return title_tag.get_text().strip() if title_tag else None

    def _get_meta_description(self, soup):
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        return meta_desc.get('content') if meta_desc else None

    def _get_meta_keywords(self, soup):
        meta_keywords = soup.find('meta', attrs={'name': 'keywords'})
        return meta_keywords.get('content') if meta_keywords else None

    def _get_h1_tags(self, soup):
        h1_tags = soup.find_all('h1')
        return [tag.get_text().strip() for tag in h1_tags]

    def _get_h2_tags(self, soup):
        h2_tags = soup.find_all('h2')
        return [tag.get_text().strip() for tag in h2_tags]

    def _get_canonical_url(self, soup):
        canonical = soup.find('link', attrs={'rel': 'canonical'})
        return canonical.get('href') if canonical else None

    def _get_schema_markup(self, soup):
        schema_scripts = soup.find_all('script', type='application/ld+json')
        return [script.string for script in schema_scripts if script.string]

    def _get_internal_links(self, soup, base_url):
        links = soup.find_all('a', href=True)
        internal_links = []
        for link in links:
            href = link['href']
            if href.startswith('/') or href.startswith(base_url):
                internal_links.append(href)
        return internal_links

    def _get_external_links(self, soup, base_url):
        links = soup.find_all('a', href=True)
        external_links = []
        for link in links:
            href = link['href']
            if href.startswith('http') and base_url not in href:
                external_links.append(href)
        return external_links

    def _get_word_count(self, soup):
        text = soup.get_text()
        words = text.split()
        return len(words)

    def _get_images_alt_text(self, soup):
        images = soup.find_all('img')
        alt_texts = []
        for img in images:
            alt = img.get('alt', '')
            if alt:
                alt_texts.append(alt)
        return alt_texts
