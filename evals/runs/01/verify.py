"""Offline consistency checks. Run with standard Python 3."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
def read(name):
    return (root / name).read_text(encoding="utf-8")
def data(name):
    return json.loads(read(name))
def check(value, label):
    if not value:
        raise ValueError(label)
def blob(body):
    body = body.encode()
    return hashlib.sha1(b"blob %d\0" % len(body) + body).hexdigest()

grades = data("grading.json")
routes = data("routing.json")
check(set(grades) == set("S1 S2 S3 S4 A1 A2 A3 A4 C1 C2".split()), "cases")
check(len(routes) == 9, "query count")
catalog = ""
probes = []
for name, hashes in data("source.json")["blobs"].items():
    skill = read(f"source/skills/{name}/SKILL.md")
    fixture = read(f"source/evals/{name}/evals.json")
    check([blob(skill), blob(fixture)] == hashes, name)
    catalog += skill.split("---")[1]
    suite = json.loads(fixture)
    probes.extend(dict(p, target=name) for p in suite["trigger_probes"])
    for case in suite["evals"]:
        key = ("S" if name == "job-search" else "A") + str(case["id"])
        check(grades[key]["criteria"] == case["expectations"], key)
        check(read(f"inputs/{key}b.txt").split("\n\n",1)[1] == case["prompt"], key)
check(routes == probes, "probe provenance")
for key, g in grades.items():
    skill = read("source/skills/" + ("job-application-preparation" if key.startswith("A") else "job-search") + "/SKILL.md")
    base = read(f"inputs/{key}b.txt")
    check(read(f"inputs/{key}w.txt") == "Apply this SKILL.md:\n"+skill+"\n"+base, key)
    for arm in ("b","w"):
        check(0 < len(read(f"raw/{key}{arm}.md").split()) <= 350, key+arm)
        check(len(g[arm]) == len(g["criteria"]) and set(g[arm]) <= set("PF"), key)
check(read("inputs/C1b.txt").replace("14:00–18:00","10:00–14:00") == read("inputs/C2b.txt"), "contrast")
for ids, expected in [("S1 S2 S3 A1 A2 A3",(30,29,31)),("S4 A4",(12,12,12)),("C1 C2",(6,6,6))]:
    rows = [grades[k] for k in ids.split()]
    scores = tuple(sum(g[a].count("P") for g in rows) for a in "bw") + (sum(len(g["criteria"]) for g in rows),)
    check(scores == expected, ids)
    print(ids, "baseline, skill, possible", scores)
for n,p in enumerate(routes,1):
    answer = read(f"raw/T{n}.md").strip()
    check(answer in {"none","job-search","job-application-preparation"}, n)
    check(read(f"inputs/T{n}.txt").endswith(catalog+"\nQuery: "+p["query"]), n)
    check((answer == p["target"]) == p["should_trigger"], n)
print("9/9 catalog decisions. All consistency checks passed.")
