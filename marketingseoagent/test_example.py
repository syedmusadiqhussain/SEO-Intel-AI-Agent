#!/usr/bin/env python3
"""
Example test script to demonstrate the Marketing & SEO Agent functionality.
This script shows how to use the tool programmatically.
"""

from seo_analyzer import SEOAnalyzer

def test_keyword_analysis():
    """Test keyword analysis functionality"""
    print("Testing keyword analysis...")
    analyzer = SEOAnalyzer()

    # Test with a sample keyword
    keyword = "python programming"
    analysis = analyzer.analyze_keyword(keyword)

    if analysis:
        print(f"✅ Keyword analysis successful for: {keyword}")
        print(f"   Search Volume: {analysis.get('search_volume_estimate')}")
        print(f"   Competition: {analysis.get('competition_level')}")
        print(f"   Top Performers: {len(analysis.get('top_performers', []))}")
        print(f"   Related Keywords: {len(analysis.get('related_keywords', []))}")
    else:
        print(f"❌ Keyword analysis failed for: {keyword}")

    return analysis

def test_competitor_analysis():
    """Test competitor page analysis functionality"""
    print("\nTesting competitor analysis...")
    analyzer = SEOAnalyzer()

    # Test with a sample URL (use a simple public page for testing)
    url = "https://example.com"
    analysis = analyzer.analyze_competitor_page(url)

    if analysis:
        print(f"✅ Competitor analysis successful for: {url}")
        print(f"   SEO Score: {analysis.get('on_page_seo_score')}/100")
        print(f"   Title: {analysis.get('title_analysis', {}).get('title', '')[:50]}...")
        print(f"   Word Count: {analysis.get('content_quality', {}).get('word_count')}")
    else:
        print(f"❌ Competitor analysis failed for: {url}")

    return analysis

def test_recommendations():
    """Test recommendation generation"""
    print("\nTesting recommendation generation...")
    analyzer = SEOAnalyzer()

    # Get sample analyses
    keyword_analysis = test_keyword_analysis()
    competitor_analysis = test_competitor_analysis()

    # Generate recommendations
    recommendations = analyzer.generate_recommendations(
        keyword_analysis,
        [competitor_analysis] if competitor_analysis else []
    )

    if recommendations:
        print(f"✅ Generated {len(recommendations)} recommendations")
        for rec in recommendations[:3]:  # Show first 3
            print(f"   • {rec['priority']}: {rec['title']}")
    else:
        print("ℹ️ No recommendations generated (this is normal for example.com)")

def main():
    """Run all tests"""
    print("🚀 Marketing & SEO Agent - Test Script")
    print("=" * 50)

    try:
        test_keyword_analysis()
        test_competitor_analysis()
        test_recommendations()

        print("\n" + "=" * 50)
        print("✅ All tests completed!")
        print("\nNote: For full functionality, add valid API keys to .env file")
        print("Serper API: https://serper.dev/")
        print("Browserless API: https://browserless.io/")

    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        print("Make sure dependencies are installed: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
