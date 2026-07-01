"""
Main Program
Runs all SEO Schema Checkers
"""

from M21_article_author_schema import check_article_author_schema
from M22_FAQPage_Schema_Checker import check_faq_schema
from M26_organization_Schema import check_organization_schema
from M24_dataset_schema import check_dataset_schema
from M29_JSON_LD_schema import check_jsonld


def print_report(title, report):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    for key, value in report.items():
        print(f"{key}: {value}")


def run_checker(label, checker, context):
    """
    Run one checker safely so one failure does not stop others.
    """
    try:
        return checker(context)
    except Exception as error:
        return {
            "factor": label,
            "status": "Failed",
            "error": str(error)
        }


def main():

    print("=" * 60)
    print("SEO SCHEMA ANALYZER")
    print("=" * 60)

    # Website URL
    website = input("\nEnter Website URL: ").strip()

    # Optional inputs
    keyword = input("Enter Primary Keyword (optional): ").strip()

    keywords_input = input(
        "Enter Multiple Keywords (comma separated, optional): "
    ).strip()

    competitor_url = input(
        "Enter Competitor URL (optional): "
    ).strip()

    keywords = []

    if keywords_input:
        keywords = [
            keyword.strip()
            for keyword in keywords_input.split(",")
            if keyword.strip()
        ]

    # Shared context for all plugins
    context = {
        "url": website,
        "keyword": keyword,
        "keywords": keywords,
        "competitor_url": competitor_url
    }

    print("\nRunning Analysis...\n")

    # Run all schema checkers through main.py
    article_report = run_checker(
        "M21 - Article + Author Schema",
        check_article_author_schema,
        context
    )

    faq_report = run_checker(
        "M22 - FAQPage Schema",
        check_faq_schema,
        context
    )

    dataset_report = run_checker(
        "M24 - Dataset Schema",
        check_dataset_schema,
        context
    )

    organization_report = run_checker(
        "M26 - Organization Schema",
        check_organization_schema,
        context
    )

    jsonld_report = run_checker(
        "M29 - JSON-LD Validation",
        check_jsonld,
        context
    )

    # Display reports
    print_report("M21 - Article + Author Schema", article_report)

    print_report("M22 - FAQPage Schema", faq_report)

    print_report("M24 - Dataset Schema", dataset_report)

    print_report("M26 - Organization Schema", organization_report)

    print_report("M29 - JSON-LD Validation", jsonld_report)


if __name__ == "__main__":
    main()