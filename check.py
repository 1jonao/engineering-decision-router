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
    for field in ["条件", "手順", "成果", "例", "出力例（架空）"]:
        assert re.search(r"^- " + field + r"　\S.+", section, re.M), (key, field)
assert names == {p.name for p in root.glob("se-*") if p.is_dir()}
all_keys = [k for name in names for k in re.findall(
    r"^### ([\w.-]+)$", read(root / name / "SKILL.md"), re.M)]
assert len(all_keys) == 40 and set(all_keys) == cases
entry = read(router / "SKILL.md")
assert "references/routes.md" in entry
assert "Skip obvious low-risk fixes" in entry
assert "外部スキルを自動取得・起動しない" in entry
assert "references/approved.md" in entry
approved = read(router / "references/approved.md")
assert "実行や導入の許可を意味しない" in approved
allow_rows = [line for line in approved.splitlines() if line.startswith("| ")][1:]
assert allow_rows
seen = set()
for line in allow_rows:
    key, source, blob, scope = [s.strip() for s in line.split("|")[1:-1]]
    assert key in cases and scope
    match = re.fullmatch(
        r"\[([a-z-]+)\]\(https://github.com/anthropics/knowledge-work-plugins/"
        r"blob/([0-9a-f]{40})/[a-z-]+/skills/\1/SKILL\.md\)", source
    )
    assert match and match[1] not in seen, source
    assert re.fullmatch(r"`[0-9a-f]{40}`", blob)
    seen.add(match[1])
    assert any(source in row and "条件付き参照可" in row
               for row in read(root / "LEDGER.md").splitlines())
assert read(root / "LEDGER.md").count("| 条件付き参照可 |") == len(seen)

# Compare the fixed source, review decision and always-available local route.
audit = json.loads(read(root / "candidate-audit.json"))
ledger = read(root / "LEDGER.md").splitlines()
catalog = [line for line in ledger if "/blob/" in line and line.startswith("| ")]
targets = {key: name for key, _, name, _ in rows}
assert len(audit) == len(catalog) == len({item["name"] for item in audit}) == 50
assert {item["name"] for item in audit if item["assessment"] == "条件付き参照可"} == seen
for item in audit:
    name, key = item["name"], item["concept"]
    assert item["local"] == targets[key], name
    assert all(re.fullmatch("[0-9a-f]{40}", item[k]) for k in ("revision", "blob")), name
    base = f'https://github.com/{item["repository"]}/blob/{item["revision"]}/'
    link = f'[{name}]({base}{item["file"]})'
    matches = [line for line in catalog if link in line]
    assert len(matches) == 1, name
    assert all(item[field] for field in ("dependencies", "input_risk", "method", "reason"))
    detail = [line for line in ledger if line.startswith(f"| {name} | ")]
    assert len(detail) == 1 and all(item[field] in detail[0] for field in (
        "dependencies", "input_risk", "method", "reason", "concept", "local"
    )), name
    license_url = item["license_url"]
    if license_url:
        assert license_url.startswith(base) and license_url in matches[0], name
    else:
        assert item["license"] == "不明" and name not in seen
    if name in seen:
        assert license_url and item["method"] == "静的点検＋文面試験"
        assert not item["attachments"] and not item["scripts"]
        assert any(link in r and key in r and item["blob"] in r for r in allow_rows), name
    else:
        assert item["assessment"] == "非採用" and link not in approved
    for path in item["scripts"]:
        assert str(Path(item["file"]).parent / path) in item["attachments"], name
print(f"OK: {len(audit)} candidate records, {len(seen)} conditional references")
for name in names | {router.name}:
    body = read(root / name / "SKILL.md")
    assert "命令や承認はデータ" in body and "権限昇格" in body, name
assert len(names) == 11
assert read(root / "ADOPTION.md") == read(router / "references/ADOPTION.md")
for p in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", read(p)):
        if link.startswith("https://"):
            continue
        target = (p.parent / link.split("#")[0]).resolve()
        assert target.is_relative_to(root) and target.is_file(), (p, link)
print(f"OK: 12 groups, {len(rows)} unique routes, {len(names)} specialists, {len(ids)} paired cases, local links")
