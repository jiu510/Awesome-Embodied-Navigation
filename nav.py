"""Search the reading list and audit episode-level navigation metrics offline."""
import argparse
import csv
import math
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
FIELDS = "task name title venue year source resource en zh".split()
EPISODE = "episode success shortest_m path_m".split()


def records(path, fields):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        header = reader.fieldnames or []
        if len(set(header)) != len(header) or not set(fields).issubset(header):
            raise ValueError("Expected unique columns including " + ", ".join(fields))
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Line {reader.line_num}: inconsistent column count")
            row = {k: v.strip() for k, v in row.items()}
            if any(not row[f] for f in fields if f != "resource"):
                raise ValueError(f"Line {reader.line_num}: empty required value")
            yield row


def catalog(path=ROOT / "catalog.csv"):
    rows = list(records(path, FIELDS))
    if not rows:
        raise ValueError("Empty catalog")
    for field in ("name", "title", "source"):
        keys = {row[field].casefold() for row in rows}
        if len(keys) != len(rows):
            raise ValueError(f"Duplicate {field}")
    for row in rows:
        if not (row["year"].isdecimal() and len(row["year"]) == 4):
            raise ValueError("Invalid year for " + row["name"])
        for field in ("source", "resource"):
            link = row[field]
            if link:
                url = urlsplit(link)
                if url.scheme != "https" or not url.hostname or any(c.isspace() for c in link):
                    raise ValueError("Invalid URL for " + row["name"])
    return rows


def search(rows, query="", task=None, since=0):
    for row in rows:
        if task and row["task"].casefold() != task.casefold():
            continue
        if int(row["year"]) < since:
            continue
        if query.casefold() in " ".join(row.values()).casefold():
            yield row


def score(path):
    """Aggregate evaluator-supplied success flags, with one row per episode."""
    seen = set()
    successes, weights = 0, []
    for row in records(path, EPISODE):
        key = row["episode"]
        if key in seen:
            raise ValueError(f"Duplicate episode {key}")
        seen.add(key)
        if row["success"] not in ("0", "1"):
            raise ValueError(f"{key}: success must be 0 or 1")
        success = int(row["success"])
        shortest, traveled = float(row["shortest_m"]), float(row["path_m"])
        if not (math.isfinite(shortest) and math.isfinite(traveled)
                and shortest > 0 and traveled >= 0):
            raise ValueError(f"{key}: need finite shortest_m > 0 and path_m >= 0")
        successes += success
        weights.append(success * shortest / max(shortest, traveled))
    count = len(seen)
    if not count:
        raise ValueError("No episodes")
    return count, successes / count, math.fsum(weights) / count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    find = sub.add_parser("find", help="Search in English or Chinese")
    find.add_argument("query", nargs="?", default="")
    find.add_argument("--task", help="Exact task tag, ignoring case")
    find.add_argument("--since", type=int, default=0)
    find.add_argument("--zh", action="store_true", help="Show Chinese notes")
    calc = sub.add_parser("score", help="Compute success rate and SPL")
    calc.add_argument("csv_path", type=Path)
    sub.add_parser("check", help="Check catalog fields and duplicates offline")
    args = parser.parse_args()
    try:
        if args.action == "score":
            n, sr, spl = score(args.csv_path)
            print(f"episodes={n}  SR={sr:.4f}  SPL={spl:.4f}")
        elif args.action == "check":
            print(f"{len(catalog())} unique records. Offline checks passed.")
        else:
            hits = list(search(catalog(), args.query, args.task, args.since))
            for row in hits:
                print(f"[{row['task']}] {row['name']} | {row['venue']} {row['year']}")
                print(row["title"])
                print(row["zh" if args.zh else "en"])
                print(row["source"])
                if row["resource"]:
                    print(row["resource"])
                print()
            print(f"{len(hits)} matches")
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
