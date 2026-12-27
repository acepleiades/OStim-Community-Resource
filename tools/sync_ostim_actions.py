"""Regenerate OCR's secondary actions from OStim Standalone 7.5.2a data."""
import argparse
from copy import deepcopy
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "Data/SKSE/Plugins/OStim"
# Each variant keeps its own stable scene ID. Never register the primary aliases.
# The exceptions below are intentional role differences from the primary action.
VARIANTS = {
    "3pp_boobjob": ("boobjob", {"actor": {"moan": False}}),
    "3pp_buttjob": ("buttjob", {"actor": {"moan": False}}),
    "3pp_cunnilingus": ("vulvaleating", {"target": {"moan": False}}),
    "3pp_femalemasturbation": ("femalemasturbation", {"target": {"moan": False, "talk": False}}),
    "3pp_gropingbreast": ("gropingbreast", {"target": {"moan": False}}),
    "3pp_gropingbutt": ("gropingbutt", {"target": {"moan": False}}),
    "3pp_gropingtesticles": ("gropingtesticles", {"actor": {"moan": False}}),
    # Both mouths share one target. Only the primary supplies alignment.
    "3pp_kissfellatio1": ("blowjob", {}),
    "3pp_kissfellatio2": ("blowjob", {"target": {"genitalAlignment": None}}),
    "3pp_kissing": ("kissing", {}),
    "3pp_lickingpenis": ("penilelicking", {"actor": {"moan": False, "muffled": False}}),
    "3pp_vaginalfingering": ("vaginalfingering", {"target": {"moan": False}}),
    # These leave the actor's regular voice channel available to audiblebreathing.
    "3pp_kissing_breathing": ("kissing", {"actor": {"moan": False, "muffled": False}}),
    "testicularlicking_breathing": ("testicularlicking", {"actor": {"moan": False, "muffled": False}}),
}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def generate(src):
    for name, (base, overrides) in VARIANTS.items():
        data = read(src / "actions" / (base + ".json"))
        for key in ("aliases", "info", "sounds"):
            data.pop(key, None)
        for role, fields in overrides.items():
            for key, value in fields.items():
                if value is None:
                    data[role].pop(key)
                else:
                    data[role][key] = value
        yield ROOT / "actions" / (name + ".json"), data
    pose = deepcopy(read(ROOT / "actions/tongueout.json"))
    pose["actor"].pop("muffled")
    yield ROOT / "actions/tonguepose.json", pose
    for cue in ("teasing", "sleeping"):
        yield ROOT / "actions" / (cue + ".json"), {
            "info": "Expression cue only. The facial expression is selected by actionActors."
        }
    # A custom action ID needs its own expression lookup. Keep the original
    # expression's weights without adding extra entries to any stock pool.
    for i in (1, 2, 3):
        expr = read(src / "facial expressions" / f"licking{i}.json")
        expr = {"actionActors": ["3pp_lickingpenis", "3pp_cunnilingus", "testicularlicking_breathing"],
                "female": expr["female"], "male": expr["male"]}
        yield ROOT / "facial expressions" / f"OCR_licking{i}.json", expr


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ostim_data", type=Path, help="OStim Standalone Data directory")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    updates = list(generate(args.ostim_data / "SKSE/Plugins/OStim"))
    for path, data in updates:
        if args.check:
            if read(path) != data:
                raise SystemExit(f"Out of date: {path}")
        else:
            path.write_bytes((json.dumps(data, indent="\t", ensure_ascii=False) + "\n").encode("utf-8"))
    print(f"{len(updates)} definitions {'verified' if args.check else 'updated'}")


if __name__ == "__main__":
    main()
