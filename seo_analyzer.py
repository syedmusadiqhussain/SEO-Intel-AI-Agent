from serper_client import SerperClient
from browserless_client import BrowserlessClient
import re
from collections import Counter

class SEOAnalyzer:
    def __init__(self):
        self.serper = SerperClient()
        self.browserless = BrowserlessClient()

    def analyze_keyword(self, keyword):
        """Analyze a keyword's SERP performance"""
        print(f"Analyzing keyword: {keyword}")

        # Get SERP data
        serp_data = self.serper.get_keyword_data(keyword)

        analysis = {
            'keyword': keyword,
            'search_volume_estimate': self._estimate_search_volume(serp_data),
            'competition_level': self._analyze_competition(serp_data),
            'top_performers': self._extract_top_performers(serp_data),
            'featured_snippets': self._extract_featured_snippets(serp_data),
            'related_keywords': self._extract_related_keywords(serp_data)
        }

        return analysis

    def analyze_competitor_page(self, url):
        """Analyze a competitor's page for SEO insights"""
        print(f"Analyzing competitor page: {url}")

        page_data = self.browserless.scrape_page_data(url)

        if not page_data:
            return None

        analysis = {
            'url': url,
            'on_page_seo_score': self._calculate_on_page_seo_score(page_data),
            'title_analysis': self._analyze_title(page_data),
            'meta_analysis': self._analyze_meta_tags(page_data),
            'heading_structure': self._analyze_headings(page_data),
            'content_quality': self._analyze_content_quality(page_data),
            'technical_seo': self._analyze_technical_seo(page_data),
            'link_profile': self._analyze_link_profile(page_data)
        }

        return analysis

    def generate_recommendations(self, keyword_analysis, competitor_analyses):
        """Generate SEO recommendations based on analysis"""
        recommendations = []

        # Keyword-based recommendations
        if keyword_analysis:
            recs = self._generate_keyword_recommendations(keyword_analysis)
            recommendations.extend(recs)

        # Competitor-based recommendations
        for competitor in competitor_analyses:
            if competitor:
                recs = self._generate_competitor_recommendations(competitor)
                recommendations.extend(recs)

        return recommendations

    def _estimate_search_volume(self, serp_data):
        """Estimate search volume based on SERP features"""
        score = 0

        if serp_data.get('answer_box'):
            score += 20
        if serp_data.get('people_also_ask'):
            score += len(serp_data['people_also_ask']) * 5
        if serp_data.get('related_searches'):
            score += len(serp_data['related_searches']) * 3

        # Simple volume estimation based on features
        if score > 50:
            return "High"
        elif score > 20:
            return "Medium"
        else:
            return "Low"

    def _analyze_competition(self, serp_data):
        """Analyze competition level"""
        organic_results = serp_data.get('organic', [])

        if len(organic_results) == 0:
            return "Unknown"

        # Check domain authorities of top results
        high_authority_domains = ['wikipedia.org', 'google.com', 'youtube.com', 'amazon.com']

        high_auth_count = 0
        for result in organic_results[:5]:
            domain = result.get('link', '').split('/')[2] if result.get('link') else ''
            if any(auth_domain in domain for auth_domain in high_authority_domains):
                high_auth_count += 1

        if high_auth_count >= 3:
            return "High"
        elif high_auth_count >= 1:
            return "Medium"
        else:
            return "Low"

    def _extract_top_performers(self, serp_data):
        """Extract top performing domains"""
        organic_results = serp_data.get('organic', [])[:10]
        performers = []

        for result in organic_results:
            domain = result.get('link', '').split('/')[2] if result.get('link') else 'Unknown'
            performers.append({
                'domain': domain,
                'title': result.get('title', ''),
                'position': result.get('position', 0)
            })

        return performers

    def _extract_featured_snippets(self, serp_data):
        """Extract featured snippets"""
        snippets = []

        if serp_data.get('answer_box'):
            snippets.append({
                'type': 'answer_box',
                'content': serp_data['answer_box'].get('answer', '')
            })

        return snippets

    def _extract_related_keywords(self, serp_data):
        """Extract related keywords"""
        keywords = []

        # From people also ask
        for question in serp_data.get('people_also_ask', []):
            keywords.append(question.get('question', ''))

        # From related searches
        for search in serp_data.get('related_searches', []):
            keywords.append(search.get('query', ''))

        return keywords[:10]  # Limit to 10

    def _calculate_on_page_seo_score(self, page_data):
        """Calculate on-page SEO score"""
        score = 0
        max_score = 100

        # Title tag (20 points)
        if page_data.get('title') and 30 <= len(page_data['title']) <= 60:
            score += 20
        elif page_data.get('title'):
            score += 10

        # Meta description (15 points)
        if page_data.get('meta_description') and 120 <= len(page_data['meta_description']) <= 160:
            score += 15
        elif page_data.get('meta_description'):
            score += 7

        # H1 tag (15 points)
        if page_data.get('h1_tags') and len(page_data['h1_tags']) == 1:
            score += 15
        elif page_data.get('h1_tags') and len(page_data['h1_tags']) > 0:
            score += 10

        # H2 tags (10 points)
        if page_data.get('h2_tags') and len(page_data['h2_tags']) > 0:
            score += 10

        # Word count (15 points)
        if page_data.get('word_count', 0) > 300:
            score += 15
        elif page_data.get('word_count', 0) > 150:
            score += 10

        # Images alt text (10 points)
        alt_texts = page_data.get('images_alt_text', [])
        if len(alt_texts) > 0:
            score += 10

        # Schema markup (10 points)
        if page_data.get('schema_markup') and len(page_data['schema_markup']) > 0:
            score += 10

        # Canonical URL (5 points)
        if page_data.get('canonical_url'):
            score += 5

        return score

    def _analyze_title(self, page_data):
        """Analyze title tag"""
        title = page_data.get('title', '')
        analysis = {
            'title': title,
            'length': len(title),
            'optimal': 30 <= len(title) <= 60,
            'contains_keyword': False,  # Would need keyword context
            'issues': []
        }

        if len(title) < 30:
            analysis['issues'].append("Title too short")
        elif len(title) > 60:
            analysis['issues'].append("Title too long")

        return analysis

    def _analyze_meta_tags(self, page_data):
        """Analyze meta tags"""
        return {
            'description': page_data.get('meta_description', ''),
            'keywords': page_data.get('meta_keywords', ''),
            'description_length': len(page_data.get('meta_description', '')),
            'has_description': bool(page_data.get('meta_description')),
            'has_keywords': bool(page_data.get('meta_keywords'))
        }

    def _analyze_headings(self, page_data):
        """Analyze heading structure"""
        return {
            'h1_count': len(page_data.get('h1_tags', [])),
            'h2_count': len(page_data.get('h2_tags', [])),
            'h1_tags': page_data.get('h1_tags', []),
            'h2_tags': page_data.get('h2_tags', [])
        }

    def _analyze_content_quality(self, page_data):
        """Analyze content quality"""
        word_count = page_data.get('word_count', 0)

        return {
            'word_count': word_count,
            'sufficient_content': word_count > 300,
            'readability_score': 'Unknown'  # Would need more advanced analysis
        }

    def _analyze_technical_seo(self, page_data):
        """Analyze technical SEO"""
        return {
            'canonical_url': page_data.get('canonical_url'),
            'has_canonical': bool(page_data.get('canonical_url')),
            'schema_markup': bool(page_data.get('schema_markup')),
            'schema_count': len(page_data.get('schema_markup', []))
        }

    def _analyze_link_profile(self, page_data):
        """Analyze link profile"""
        return {
            'internal_links_count': len(page_data.get('internal_links', [])),
            'external_links_count': len(page_data.get('external_links', [])),
            'internal_links': page_data.get('internal_links', [])[:10],  # Sample
            'external_links': page_data.get('external_links', [])[:10]   # Sample
        }

    def _generate_keyword_recommendations(self, analysis):
        """Generate keyword-based recommendations"""
        recommendations = []

        competition = analysis.get('competition_level', 'Unknown')

        if competition == 'High':
            recommendations.append({
                'type': 'keyword',
                'priority': 'High',
                'title': 'High Competition Keyword',
                'description': f"'{analysis['keyword']}' has high competition. Consider long-tail variations or related keywords."
            })
        elif competition == 'Low':
            recommendations.append({
                'type': 'keyword',
                'priority': 'Low',
                'title': 'Low Competition Opportunity',
                'description': f"'{analysis['keyword']}' has low competition. This could be a good ranking opportunity."
            })

        related_keywords = analysis.get('related_keywords', [])
        if related_keywords:
            recommendations.append({
                'type': 'keyword',
                'priority': 'Medium',
                'title': 'Related Keywords to Target',
                'description': f"Consider targeting these related keywords: {', '.join(related_keywords[:5])}"
            })

        return recommendations

    def _generate_competitor_recommendations(self, analysis):
        """Generate competitor-based recommendations"""
        recommendations = []
        seo_score = analysis.get('on_page_seo_score', 0)

        if seo_score < 50:
            recommendations.append({
                'type': 'on_page',
                'priority': 'High',
                'title': 'Improve On-Page SEO Score',
                'description': f"Your on-page SEO score is {seo_score}/100. Focus on title tags, meta descriptions, and content structure."
            })

        title_analysis = analysis.get('title_analysis', {})
        if title_analysis.get('issues'):
            recommendations.append({
                'type': 'on_page',
                'priority': 'High',
                'title': 'Fix Title Tag Issues',
                'description': f"Title issues: {', '.join(title_analysis['issues'])}"
            })

        heading_analysis = analysis.get('heading_structure', {})
        if heading_analysis.get('h1_count', 0) != 1:
            recommendations.append({
                'type': 'on_page',
                'priority': 'Medium',
                'title': 'Fix Heading Structure',
                'description': f"You have {heading_analysis['h1_count']} H1 tags. Each page should have exactly one H1 tag."
            })

        content_analysis = analysis.get('content_quality', {})
        if not content_analysis.get('sufficient_content', False):
            recommendations.append({
                'type': 'content',
                'priority': 'High',
                'title': 'Increase Content Length',
                'description': f"Your page has {content_analysis['word_count']} words. Aim for at least 300 words for better SEO."
            })

        return recommendations
