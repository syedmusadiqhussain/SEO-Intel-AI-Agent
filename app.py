from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from seo_analyzer import SEOAnalyzer
import json

app = Flask(__name__)
CORS(app)

# Initialize the SEO analyzer
analyzer = SEOAnalyzer()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()

        keyword = data.get('keyword', '').strip()
        competitors = data.get('competitors', [])

        # Validate input
        if not keyword and not competitors:
            return jsonify({
                'success': False,
                'error': 'Please provide either a keyword or competitor URLs'
            })

        results = {
            'keyword_analysis': None,
            'competitor_analyses': [],
            'recommendations': []
        }

        # Analyze keyword if provided
        if keyword:
            print(f"Analyzing keyword: {keyword}")
            keyword_analysis = analyzer.analyze_keyword(keyword)
            results['keyword_analysis'] = keyword_analysis

        # Analyze competitor pages if provided
        if competitors:
            print(f"Analyzing {len(competitors)} competitor pages")
            for url in competitors:
                print(f"  • {url}")
                competitor_analysis = analyzer.analyze_competitor_page(url.strip())
                if competitor_analysis:
                    results['competitor_analyses'].append(competitor_analysis)

        # Generate recommendations
        print("Generating SEO recommendations")
        recommendations = analyzer.generate_recommendations(
            results['keyword_analysis'],
            results['competitor_analyses']
        )
        results['recommendations'] = recommendations

        return jsonify({
            'success': True,
            'data': results
        })

    except Exception as e:
        print(f"Error during analysis: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    print("Starting Marketing & SEO Agent Web Interface")
    print("Open your browser to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
