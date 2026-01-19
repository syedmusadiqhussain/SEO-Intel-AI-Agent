# Marketing & SEO Agent

A powerful Python tool that helps digital marketers analyze search engine results (SERPs) and competitor websites to generate actionable SEO recommendations. Uses Serper API for SERP data and Browserless for anti-bot-resistant page scraping.

## Features

- **SERP Analysis**: Analyze keyword performance, competition levels, and search volume estimates
- **Competitor Analysis**: Scrape and analyze competitor pages for SEO insights
- **On-Page SEO Scoring**: Calculate comprehensive on-page SEO scores
- **Smart Recommendations**: Generate prioritized SEO recommendations based on analysis
- **Anti-Bot Resistant**: Uses Browserless headless browser to bypass anti-scraping measures
- **Multiple Output Formats**: JSON and human-readable text output
- **CLI Interface**: Easy-to-use command-line interface

## Prerequisites

- Python 3.7+
- Serper API key ([Get one here](https://serper.dev/))
- Browserless API key ([Get one here](https://browserless.io/))

## Installation

1. Clone or download this repository
2. Navigate to the project directory:
   ```bash
   cd marketingseoagent
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure API keys in `.env` file:
   ```
   SERPER_API_KEY=your_serper_api_key_here
   BROWSERLESS_API_KEY=your_browserless_api_key_here
   ```

## Usage

### Web Interface (Recommended)

The easiest way to use the Marketing & SEO Agent is through the beautiful web interface:

1. Start the web server:
```bash
python app.py
```

2. Open your browser to: http://localhost:5000

3. Enter a keyword to analyze and/or competitor URLs (one per line)

4. Click "Analyze & Generate Report" to get instant results

### Command Line Interface

Analyze a keyword:
```bash
python main.py --keyword "digital marketing"
```

Analyze competitor pages:
```bash
python main.py --competitors "https://competitor1.com" "https://competitor2.com"
```

Combine keyword and competitor analysis:
```bash
python main.py --keyword "digital marketing" --competitors "https://competitor1.com" "https://competitor2.com"
```

### Advanced Options

Verbose output:
```bash
python main.py --keyword "digital marketing" --verbose
```

JSON output:
```bash
python main.py --keyword "digital marketing" --output json
```

### Command Line Arguments

- `--keyword`: Keyword to analyze in SERPs
- `--competitors`: Space-separated list of competitor URLs
- `--output`: Output format (`text` or `json`, default: `text`)
- `--verbose`: Enable detailed output

## Output

### Text Output (Default)
Human-readable report with:
- Keyword analysis (search volume, competition level)
- Competitor page scores and details
- Prioritized SEO recommendations (High, Medium, Low priority)

### JSON Output
Structured data for integration with other tools:
```json
{
  "keyword_analysis": {
    "keyword": "digital marketing",
    "search_volume_estimate": "High",
    "competition_level": "High",
    "top_performers": [...],
    "related_keywords": [...]
  },
  "competitor_analyses": [...],
  "recommendations": [...]
}
```

## Analysis Features

### SERP Analysis
- Search volume estimation based on SERP features
- Competition level analysis
- Top performing domains
- Featured snippets extraction
- Related keywords discovery

### Competitor Page Analysis
- On-page SEO scoring (100-point scale)
- Title tag analysis and optimization suggestions
- Meta description and keywords evaluation
- Heading structure validation (H1, H2 tags)
- Content quality assessment (word count, readability)
- Technical SEO checks (canonical URLs, schema markup)
- Link profile analysis (internal/external links)
- Image alt text evaluation

### Recommendations
- Keyword targeting suggestions
- On-page SEO improvements
- Content optimization advice
- Technical SEO fixes
- Prioritized action items

## API Keys Setup

### Serper API
1. Sign up at [serper.dev](https://serper.dev/)
2. Get your API key from the dashboard
3. Add to `.env` file: `SERPER_API_KEY=your_key_here`

### Browserless API
1. Sign up at [browserless.io](https://browserless.io/)
2. Get your API key
3. Add to `.env` file: `BROWSERLESS_API_KEY=your_key_here`

## Project Structure

```
SEO-Intel-AI-Agent/
├── app.py                  # Flask web application
├── main.py                 # CLI application entry point
├── seo_analyzer.py         # Main analysis logic
├── serper_client.py        # Serper API integration
├── browserless_client.py   # Browserless API integration
├── test_example.py         # Example test script
├── index.html              # Beautiful web interface
├── requirements.txt        # Python dependencies
├── .env                    # API keys (create this file)
├── .gitignore              # Git ignore rules
└── README.md              # This file
```

## Error Handling

The tool includes comprehensive error handling for:
- Missing API keys
- Network connectivity issues
- Invalid URLs
- API rate limits
- Page loading failures

## Rate Limits & Costs

- **Serper API**: 2,500 searches/month free, then $0.006 per search
- **Browserless API**: Pay-per-use pricing based on usage

Monitor your API usage to avoid unexpected charges.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Support

For issues or questions:
1. Check the error messages for common problems
2. Verify API keys are correctly configured
3. Ensure internet connectivity
4. Check API service status

## Changelog

### v1.1.0
- Added beautiful Flask web interface
- Modern responsive UI with gradient design
- Real-time analysis with loading indicators
- Visual SEO scoring and recommendations display
- Enhanced error handling and user feedback

### v1.0.0
- Initial release
- SERP analysis via Serper API
- Competitor page analysis via Browserless
- On-page SEO scoring
- CLI interface
- JSON and text output formats
