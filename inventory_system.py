# pylint: disable=C0114,C0116
from __future__ import annotations
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional

FMT = "%(asctime)s | %(levelname)s | %(message)s"
logging.basicConfig(level=logging.INFO, format=FMT)
log = logging.getLogger("inventory")

records: Dict[str, int] = {}


def insert_item(name: str = "unknown", amount: int = 0, track: Optional[List[str]] = None) -> None:
    if track is None:
        track = []
    if not isinstance(name, str) or not isinstance(amount, int) or not name:
        return
    records[name] = records.get(name, 0) + amount
    # wrap the message to avoid a too-long single line
    track.append(
        f"{datetime.now()}: {amount} added to {name}"
    )
    log.info("Added %d of %s (now %d)", amount, name, records[name])



def delete_item(name: str, amount: int) -> None:
    if not isinstance(name, str) or not isinstance(amount, int) or amount < 0:
        return
    if name not in records:
        return
    diff = records[name] - amount
    if diff <= 0:
        del records[name]
        log.info("%s removed completely", name)
    else:
        records[name] = diff
        log.info("%s reduced by %d (remaining %d)", name, amount, diff)


def quantity_of(name: str) -> int:
    return records.get(name, 0)


def load_file(path: str = "inventory.json") -> None:
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        records.clear()
        return
    except json.JSONDecodeError:
        records.clear()
        return
    if isinstance(data, dict):
        cleaned: Dict[str, int] = {}
        for k, v in data.items():
            try:
                cleaned[str(k)] = int(v)
            except (ValueError, TypeError):
                continue
        records.clear()
        records.update(cleaned)


def save_file(path: str = "inventory.json") -> None:
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2)
    except OSError:
        pass


def report() -> None:
    if not records:
        print("No items.")
        return
    for k, v in records.items():
        print(f"{k}: {v}")


def below_limit(limit: int = 5) -> List[str]:
    if not isinstance(limit, int) or limit < 0:
        limit = 5
    return [k for k, v in records.items() if v < limit]


def main() -> None:
    logs: List[str] = []
    insert_item("apple", 10, logs)
    insert_item("banana", 2, logs)
    insert_item(101, "ten", logs)
    delete_item("apple", 3)
    delete_item("orange", 1)
    print("Apple stock:", quantity_of("apple"))
    print("Low stock:", below_limit())
    save_file()
    load_file()
    report()


if __name__ == "__main__":
    main()
