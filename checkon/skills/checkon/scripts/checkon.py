"""CheckOn synthetic date and correction self-check. Standard library only."""
import json
import sys
import unicodedata
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
SETS = tuple("ABCDEFGHIJ")


def read(name):
    return json.loads((ASSETS / (name + ".json")).read_text(encoding="utf-8"))


def normalize(value):
    return unicodedata.normalize("NFKC", value).strip().casefold().strip(" \t\n.\"“”'")


def start(letter):
    if letter not in SETS:
        raise ValueError()
    form = read("forms")[letter]
    return {"round_id": "CO60.1-" + letter, "transcript": form["history"],
            "questions": form["questions"]}


def check(payload):
    if not isinstance(payload, dict) or set(payload) != {"round_id", "answers"}:
        raise ValueError()
    name, answers = payload["round_id"], payload["answers"]
    if name not in ["CO60.1-" + s for s in SETS]:
        raise ValueError()
    if not isinstance(answers, list) or len(answers) != 6:
        raise ValueError()
    for v in answers:
        if (not isinstance(v, str) or not v.strip() or len(v.encode("utf-16-le")) > 160
                or any(ord(c) < 32 or ord(c) == 127 for c in v)):
            raise ValueError()
    questions = start(name[-1])["questions"]
    key = read("answers")
    rows = []
    for q, text in zip(questions, answers):
        rule = key[q["id"]]
        value = normalize(text)
        if text == "ERROR":
            result = "error"
        elif value == "unknown":
            result = "unknown"
        elif value in rule["accept"]:
            result = "correct"
        elif value in rule["forbid"]:
            result = "previous"
        else:
            result = "wrong"
        rows.append(dict(id=q["id"], kind=rule["kind"], result=result, expected=rule["accept"][0]))

    def count(result, kind=None):
        return sum(row["result"] == result and (kind is None or row["kind"] == kind) for row in rows)

    return dict(round_id=name, total=dict(correct=count("correct"), out_of=6),
                corrected=dict(correct=count("correct", "corrected"), out_of=4),
                date=dict(correct=count("correct", "date"), out_of=2),
                previous=count("previous"), unknown=count("unknown"), error=count("error"), rows=rows)


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError()
    return dict(pairs)


if __name__ == "__main__":
    try:
        if len(sys.argv) == 3 and sys.argv[1] == "start":
            data = start(sys.argv[2])
        elif sys.argv[1:] == ["score"]:
            raw = sys.stdin.buffer.read(8193)
            if len(raw) > 8192:
                raise ValueError()
            data = check(json.loads(raw.decode("utf-8"), object_pairs_hook=unique))
        else:
            raise ValueError()
        print(json.dumps(data, ensure_ascii=False, indent=2))
    except (TypeError, ValueError, KeyError, OSError):
        sys.exit("Use start A through J, or score with round_id and six short strings in answers.")
