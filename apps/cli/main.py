import argparse
import sys

from modules.system_health import run_checks, save_report, to_json


def main():
    parser = argparse.ArgumentParser(description="Local system health checker")
    parser.add_argument("--dirs", nargs="*", default=["."],
                        help="Directories to check")
    parser.add_argument("--output", "-o",
                        help="Save report, e.g. data/reports/health.json")
    args = parser.parse_args()

    report = run_checks(args.dirs)

    if args.output:
        try:
            path = save_report(report, args.output)
            print(f"Report saved to {path}", file=sys.stderr)
        except OSError as exc:
            print(f"Could not save report: {exc}", file=sys.stderr)
            print(to_json(report))
            return 2
    else:
        print(to_json(report))

    return 0 if report["status"] == "healthy" else 1


if __name__ == "__main__":
    sys.exit(main())