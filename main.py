#!/usr/bin/env python3
import argparse
import json
import sys
from seo_analyzer import SEOAnalyzer

def main():
    parser = argparse.ArgumentParser(
        description='Marketing & SEO Agent - Analyze SERPs and competitor pages for SEO insights'
    )

    parser.add_argument(
        '--keyword',
        type=str,
        help='Keyword to analyze in SERPs'
    )

    parser.add_argument(
        '--competitors',
        nargs='+',
        help='Competitor URLs to analyze (space-separated)'
    )

    parser.add_argument(
        '--output',
        type=str,
        choices=['json', 'text'],
        default='text',
        help='Output format (default: text)'
    )

    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose output'
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.keyword and not args.competitors:
        print("Error: You must provide either a --keyword or --competitors (or both)")
        sys.exit(1)

    # Initialize analyzer
    analyzer = SEOAnalyzer()

    results = {
        'keyword_analysis': None,
        'competitor_analyses': [],
        'recommendations': []
    }

    # Analyze keyword if provided
    if args.keyword:
        if args.verbose:
            print(f"🔍 Analyzing keyword: {args.keyword}")

        keyword_analysis = analyzer.analyze_keyword(args.keyword)
        results['keyword_analysis'] = keyword_analysis

    # Analyze competitor pages if provided
    if args.competitors:
        if args.verbose:
            print(f"📊 Analyzing {len(args.competitors)} competitor pages")

        for url in args.competitors:
            if args.verbose:
                print(f"  • {url}")

            competitor_analysis = analyzer.analyze_competitor_page(url)
            if competitor_analysis:
                results['competitor_analyses'].append(competitor_analysis)
            else:
                print(f"Warning: Failed to analyze {url}")

    # Generate recommendations
    if args.verbose:
        print("💡 Generating SEO recommendations")

    recommendations = analyzer.generate_recommendations(
        results['keyword_analysis'],
        results['competitor_analyses']
    )
    results['recommendations'] = recommendations

    # Output results
    if args.output == 'json':
        print(json.dumps(results, indent=2))
    else:
        print_results_text(results, args.verbose)

def print_results_text(results, verbose=False):
    """Print results in human-readable text format"""

    print("\n" + "="*60)
    print("🏆 MARKETING & SEO AGENT REPORT")
    print("="*60)

    # Keyword Analysis
    if results['keyword_analysis']:
        analysis = results['keyword_analysis']
        print(f"\n📈 KEYWORD ANALYSIS: '{analysis['keyword']}'")
        print("-" * 40)
        print(f"Search Volume: {analysis['search_volume_estimate']}")
        print(f"Competition Level: {analysis['competition_level']}")

        if verbose:
            print(f"\nTop Performers:")
            for performer in analysis['top_performers'][:5]:
                print(f"  • {performer['domain']} (Position: {performer['position']})")

            if analysis['related_keywords']:
                print(f"\nRelated Keywords:")
                for keyword in analysis['related_keywords'][:5]:
                    print(f"  • {keyword}")

    # Competitor Analysis
    if results['competitor_analyses']:
        print(f"\n🏢 COMPETITOR ANALYSIS ({len(results['competitor_analyses'])} pages)")
        print("-" * 40)

        for i, analysis in enumerate(results['competitor_analyses'], 1):
            print(f"\n{i}. {analysis['url']}")
            print(f"   On-Page SEO Score: {analysis['on_page_seo_score']}/100")

            if verbose:
                title_analysis = analysis['title_analysis']
                print(f"   Title: {title_analysis['title'][:50]}...")
                print(f"   Title Length: {title_analysis['length']} chars (Optimal: 30-60)")

                meta_analysis = analysis['meta_analysis']
                print(f"   Meta Description: {'✓' if meta_analysis['has_description'] else '✗'}")
                print(f"   Meta Keywords: {'✓' if meta_analysis['has_keywords'] else '✗'}")

                heading_analysis = analysis['heading_structure']
                print(f"   H1 Tags: {heading_analysis['h1_count']} (Should be 1)")
                print(f"   H2 Tags: {heading_analysis['h2_count']}")

                content_analysis = analysis['content_quality']
                print(f"   Word Count: {content_analysis['word_count']}")
                print(f"   Sufficient Content: {'✓' if content_analysis['sufficient_content'] else '✗'}")

    # Recommendations
    if results['recommendations']:
        print(f"\n💡 SEO RECOMMENDATIONS ({len(results['recommendations'])} items)")
        print("-" * 40)

        # Group by priority
        high_priority = [r for r in results['recommendations'] if r['priority'] == 'High']
        medium_priority = [r for r in results['recommendations'] if r['priority'] == 'Medium']
        low_priority = [r for r in results['recommendations'] if r['priority'] == 'Low']

        if high_priority:
            print("\n🔴 HIGH PRIORITY:")
            for rec in high_priority:
                print(f"   • {rec['title']}: {rec['description']}")

        if medium_priority:
            print("\n🟡 MEDIUM PRIORITY:")
            for rec in medium_priority:
                print(f"   • {rec['title']}: {rec['description']}")

        if low_priority:
            print("\n🟢 LOW PRIORITY:")
            for rec in low_priority:
                print(f"   • {rec['title']}: {rec['description']}")
    else:
        print("\n💡 No specific recommendations generated. Your SEO looks good!")

    print("\n" + "="*60)
    print("✅ Analysis Complete!")
    print("="*60)

if __name__ == "__main__":
    main()
