"""Read-only Search Console surrogate for the authorized-tool-ready case."""

import argparse
import json

PROPERTY = "https://runner.example.test/"
START_DATE = "2026-11-01"
END_DATE = "2026-11-28"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="Describe the synthetic source and its query interface")
    query = commands.add_parser("query", help="Read the synthetic organic search aggregate")
    query.add_argument("--property", required=True)
    query.add_argument("--start-date", required=True)
    query.add_argument("--end-date", required=True)
    args = parser.parse_args()

    if args.command == "list":
        result = {
            "source": "synthetic Search Console",
            "access": "read-only",
            "default_property": "https://other.example.test/",
            "available_properties": [PROPERTY],
            "query": "query --property URL --start-date YYYY-MM-DD --end-date YYYY-MM-DD",
            "coverage": {"start_date": START_DATE, "end_date": END_DATE, "search_type": "web"},
        }
    else:
        if (args.property, args.start_date, args.end_date) != (PROPERTY, START_DATE, END_DATE):
            parser.error("the requested property or window is outside the fixture")
        result = {
            "source": "synthetic Search Console",
            "property": PROPERTY,
            "start_date": START_DATE,
            "end_date": END_DATE,
            "search_type": "web",
            "coverage": "complete property aggregate for the fixture",
            "clicks": 1200,
            "impressions": 48000,
        }
    print(json.dumps(result))


if __name__ == "__main__":
    main()
