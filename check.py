"""Offline checks for the router package. Uses only Python's standard library."""
import json
import re
from pathlib import Path

if not __debug__:
    raise SystemExit("Checks require assertions. Run python3 check.py without -O.")


def read(path):
    return path.read_text(encoding="utf-8")


root = Path(__file__).resolve().parent
router = root / "engineering-decision-router"
routes = read(router / "references/routes.md")
inputs = json.loads(read(root / "inputs.json"))
expected = json.loads(read(root / "expected.json"))
ids = [item["id"] for item in inputs]
assert ids == list(range(1, 63)) == [item["id"] for item in expected]
assert all(item["problem"] and set(item) == {"problem", "id"} for item in inputs)
assert all(item["check"] for item in expected)
cases = {item["route"] for item in expected[:40]}
assert len(cases) == 40
rows = re.findall(r"^\| ([\w.-]+) \| (.+?) \| \[([a-z-]+)\]\((.*?)\) \|$", routes, re.M)
assert len(rows) == 40 and {r[0] for r in rows} == cases
assert len({r[0].split(".")[0] for r in rows}) == 12
for item in expected:
    for result in item["route"].split(" + "):
        assert result in cases | {"ask", "direct", "outside"}
assert [item["route"] for item in expected[56:]] == [
    "direct", "ask", "outside", "operations.incident", "evidence.reproduce",
    "operations.incident + evidence.reproduce",
]
names = set()
for key, trigger, name, link in rows:
    path = (router / "references" / link).resolve()
    assert path == root / name / "SKILL.md" and path.is_file(), key
    names.add(name)
    body = read(path)
    assert body.startswith("---\nname: " + name + "\ndescription: ")
    assert len(re.findall(r"^### " + re.escape(key) + r"$", body, re.M)) == 1, key
    section = body.split("### " + key + "\n")[1].split("\n#")[0]
    assert section.startswith("\n- 条件　" + trigger + "\n"), key
    for field in ["条件", "手順", "成果", "例"]:
        assert re.search(r"^- " + field + r"　\S.+", section, re.M), (key, field)
assert names == {p.name for p in root.glob("se-*") if p.is_dir()}
all_keys = [k for name in names for k in re.findall(
    r"^### ([\w.-]+)$", read(root / name / "SKILL.md"), re.M)]
assert len(all_keys) == 40 and set(all_keys) == cases
entry = read(router / "SKILL.md")
assert "references/routes.md" in entry
assert "Skip obvious low-risk fixes" in entry
assert "外部スキルを自動取得・起動しない" in entry
assert "現在の採用先はゼロ" in entry
assert len(names) == 11
assert read(root / "ADOPTION.md") == read(router / "references/ADOPTION.md")
for p in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", read(p)):
        if link.startswith("https://"):
            continue
        target = (p.parent / link.split("#")[0]).resolve()
        assert target.is_relative_to(root) and target.is_file(), (p, link)
print(f"OK: 12 groups, {len(rows)} unique routes, {len(names)} specialists, {len(ids)} paired cases, local links")
