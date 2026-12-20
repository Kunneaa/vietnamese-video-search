"""Stream validated UTF-8 JSON Lines cues from stdin. Return matched cues as JSON Lines."""
import argparse
import json
import sys

from .cues import search_cues


def run(query, source, dest):
    def rows():
        for number, line in enumerate(source, 1):
            try:
                row = json.loads(line)
                if not isinstance(row, dict) or any(
                    not isinstance(row.get(key), str) for key in ("text", "start_ts", "end_ts")
                ):
                    raise ValueError
                yield row
            except ValueError as error:
                raise ValueError(f"Invalid cue on line {number}") from error
    for start, end, text in search_cues(rows(), query):
        print(json.dumps(dict(start=start, end=end, text=text), ensure_ascii=False), file=dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    try:
        run(parser.parse_args().query, sys.stdin, sys.stdout)
    except ValueError as error:
        parser.error(str(error))
