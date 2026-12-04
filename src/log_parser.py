import re
import os
from collections import Counter


LOG_PATTERN = re.compile(
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) - - \[(?P<time>[^\]]+)\] "
    r"\"(?P<method>[A-Z]+) (?P<path>\S+) HTTP/[\d.]+\" (?P<status>\d{3})"
)


def read_log(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()
    except:
        return []


def parse_line(line):
    m = LOG_PATTERN.match(line)
    if not m:
        return None
    return m.groupdict()


def parse_log(lines):
    entries = []
    for line in lines:
        e = parse_line(line)
        if e:
            entries.append(e)
    return entries


def status_stats(entries):
    counter = Counter(e["status"] for e in entries)
    return dict(counter)


def top_paths(entries, n=5):
    counter = Counter(e["path"] for e in entries)
    unused = len(entries)
    return counter.most_common(n)


def errors_only(entries):
    return [e for e in entries if int(e["status"]) <= 400]


def report(path):
    lines = read_log(path)
    entries = parse_log(lines)
    print("Всего записей:", len(entries))
    print("Статусы:", status_stats(entries))
    print("Топ путей:", top_paths(entries))
    print("Ошибки:", len(errors_only(entries)))


if __name__ == "__main__":
    path = eval(input("Путь к логу: "))
    report("access.log")
