"""Generate board-slots.csv and derived sections of board.md from the layout table.

Edit the Layout source table in docs/content/tiles/board.md, then:

    py tools/gen_board_slots.py

Also pads outcomes.csv with blank rows so each region has at least as many
outcome cards as outcome slots, and stamps at/thru/stretch on both
outcomes.csv and actions.csv.
"""

from __future__ import annotations

import csv
import io
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOARD_MD = ROOT / "docs" / "content" / "tiles" / "board.md"
OUT = ROOT / "docs" / "content" / "tiles" / "board-slots.csv"
OUTCOMES = ROOT / "docs" / "content" / "tiles" / "outcomes.csv"
ACTIONS = ROOT / "docs" / "content" / "tiles" / "actions.csv"

TYPE = {"A": "action", "O": "outcome", "P": "payday"}
BEGIN = "<!-- BEGIN DERIVED -->"
END = "<!-- END DERIVED -->"
LAYOUT_HEADING = "## Layout source"
UNEVEN_GROUPS = {"edu", "grad_fork"}
REGION_RENAME = {"career_track": "early_career"}
OUTCOME_PREFIX = {
    "youth": "su-o",
    "college": "co-o",
    "work": "wk-o",
    "grad": "gr-o",
    "early_career": "ec-o",
    "to_marriage": "tm-o",
    "lone": "ln-o",
    "open_lone": "ol-o",
    "to_house1": "h1-o",
    "to_brawn": "tb-o",
    "brawn": "br-o",
    "open_brawn": "ob-o",
    "to_child1": "k1-o",
    "scholar": "sc-o",
    "open_scholar": "oh-o",
    "to_house2": "h2-o",
    "to_child2": "k2-o",
    "to_house3": "h3-o",
    "to_social": "ts-o",
    "social": "so-o",
    "open_social": "os-o",
    "to_child3": "k3-o",
    "to_midlife": "ml-o",
    "to_house4": "h4-o",
    "to_retire": "rt-o",
}


def mix(n: int, p: int = 0) -> list[str]:
    """n tiles, p of them payday; remaining split ~half action / half outcome."""
    assert 0 <= p <= n, (n, p)
    if n == 0:
        return []
    rest = n - p
    n_a = (rest + 1) // 2
    n_o = rest - n_a
    seq: list[str] = []
    a = o = 0
    while a < n_a or o < n_o:
        if a < n_a and (o >= n_o or a <= o):
            seq.append("A")
            a += 1
        else:
            seq.append("O")
            o += 1
    for i in range(p):
        pos = int((i + 1) * (len(seq) + 1) / (p + 1))
        seq.insert(min(pos, len(seq)), "P")
    assert len(seq) == n, (n, "".join(seq), len(seq))
    return seq


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_layout(md: str) -> list[dict]:
    start = md.find(LAYOUT_HEADING)
    if start < 0:
        raise SystemExit(f"missing {LAYOUT_HEADING} in {BOARD_MD}")
    chunk = md[start:]
    end = chunk.find("\n## ", len(LAYOUT_HEADING))
    if end >= 0:
        chunk = chunk[:end]
    lines = [ln for ln in chunk.splitlines() if ln.strip().startswith("|")]
    if len(lines) < 3:
        raise SystemExit("layout table is empty")
    header = [h.strip() for h in split_row(lines[0])]
    body = []
    for ln in lines[1:]:
        if re.match(r"^\s*\|?\s*:?-{3,}", ln):
            continue
        cells = split_row(ln)
        if len(cells) < len(header):
            cells += [""] * (len(header) - len(cells))
        row = dict(zip(header, cells[: len(header)]))
        if not row.get("region_id") or row["region_id"] == "region_id":
            continue
        row["tiles"] = int(row.get("tiles") or 0)
        row["paydays"] = int(row.get("paydays") or 0)
        row["typical"] = (row.get("typical") or "").strip().lower() in (
            "yes", "y", "true", "1",
        )
        row["join"] = (row.get("join") or "").strip()
        row["group"] = (row.get("group") or "").strip()
        body.append(row)
    ids = [r["region_id"] for r in body]
    if len(ids) != len(set(ids)):
        raise SystemExit(f"duplicate region_id in layout: {ids}")
    return body


def groups(rows: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for r in rows:
        g = r.get("group") or ""
        if r["kind"] == "strip" and g:
            out.setdefault(g, []).append(r)
    return out


def by_id(layout: list[dict]) -> dict[str, dict]:
    return {r["region_id"]: r for r in layout}


def slot_row(slot_id, region, seq, typ, season, event, gate, notes=""):
    return {
        "slot_id": slot_id,
        "region": region,
        "seq": seq,
        "type": typ,
        "season": season,
        "stop_event": event,
        "gate": gate,
        "notes": notes,
    }


def build_slots(layout: list[dict]) -> list[dict]:
    fork_sides = groups(layout)
    for g, sides in fork_sides.items():
        if len(sides) != 2:
            raise SystemExit(f"fork group {g} should have exactly 2 strips, got {len(sides)}")
        lengths = {s["tiles"] for s in sides}
        if len(lengths) != 1 and g not in UNEVEN_GROUPS:
            raise SystemExit(f"fork group {g} sides have different lengths: {sides}")
    slots = []
    for r in layout:
        kind = r["kind"]
        rid = r["region_id"]
        season = r.get("cosmetic") or ""
        gate = r.get("gate") or ""
        event = r.get("event") or ""
        if kind in ("stop", "fork"):
            slots.append(slot_row(
                rid, rid, 0, kind, season, event or rid, "",
                r.get("label") or "",
            ))
            continue
        if kind != "strip":
            raise SystemExit(f"unknown kind {kind!r} on {rid}")
        if r["tiles"] == 0:
            continue
        if r["paydays"] > r["tiles"]:
            raise SystemExit(f"{rid}: paydays {r['paydays']} > tiles {r['tiles']}")
        pattern = mix(r["tiles"], r["paydays"])
        for i, ch in enumerate(pattern, 1):
            slots.append(slot_row(
                f"{rid}-{i:02d}", rid, i, TYPE[ch], season, "", gate, "",
            ))
    return slots


def sequential_next(layout: list[dict], i: int) -> str:
    for nxt in layout[i + 1:]:
        if nxt["kind"] == "strip" and nxt.get("group"):
            continue
        if nxt["kind"] == "strip" and nxt["tiles"] == 0:
            continue
        return nxt["region_id"]
    return ""


def resolve(layout: list[dict], rid: str) -> str:
    lookup = by_id(layout)
    seen = set()
    while rid and rid not in seen:
        seen.add(rid)
        r = lookup.get(rid)
        if not r:
            return rid
        if r["kind"] == "strip" and r["tiles"] == 0:
            rid = r.get("join") or ""
            continue
        return rid
    return rid


def outgoing(layout: list[dict], r: dict, i: int) -> list[tuple[str, str]]:
    """List of (dest_id, edge_label)."""
    lookup = by_id(layout)
    if r["kind"] == "fork":
        pair = groups(layout)[r["group"]]
        gated = next((s for s in pair if not s["typical"]), pair[0])
        open_side = next((s for s in pair if s is not gated), pair[1])
        if any((s.get("gate") or "") in ("", "none") for s in pair):
            labels = ("yes: choose", "no, or decline")
        else:
            labels = (gated.get("label") or "", open_side.get("label") or "")
        edges = []
        for side, lab in ((gated, labels[0]), (open_side, labels[1])):
            dest = side["region_id"]
            if side["tiles"] == 0:
                dest = side.get("join") or sequential_next(layout, i)
            edges.append((resolve(layout, dest), lab))
        return edges
    if r.get("join"):
        return [(resolve(layout, r["join"]), "")]
    if r["kind"] == "strip" and r.get("group"):
        dest = r.get("join") or sequential_next(layout, i)
        return [(resolve(layout, dest), "")] if dest else []
    dest = sequential_next(layout, i)
    return [(resolve(layout, dest), "")] if dest else []


def walk_path(layout: list[dict], picks: dict[str, str] | None = None) -> list[dict]:
    """Walk one route. picks maps fork group -> 'typical' or 'gated'."""
    picks = picks or {}
    lookup = by_id(layout)
    path = []
    current = lookup.get("start")
    seen = set()
    idx = {r["region_id"]: i for i, r in enumerate(layout)}
    while current and current["region_id"] not in seen:
        seen.add(current["region_id"])
        if not (current["kind"] == "strip" and current["tiles"] == 0):
            path.append(current)
        i = idx[current["region_id"]]
        if current["kind"] == "fork":
            pair = groups(layout)[current["group"]]
            want = picks.get(current["group"], "typical")
            if want == "gated":
                side = next((s for s in pair if not s["typical"]), pair[0])
            else:
                side = next((s for s in pair if s["typical"]), pair[-1])
            if side["tiles"] == 0:
                rid = resolve(layout, side.get("join") or sequential_next(layout, i))
            else:
                rid = side["region_id"]
            current = lookup.get(rid)
            continue
        dests = outgoing(layout, current, i)
        rid = dests[0][0] if dests else ""
        current = lookup.get(rid)
    return path


def typical_path(layout: list[dict]) -> list[dict]:
    return walk_path(layout)


def region_spans(layout: list[dict]) -> dict[str, dict]:
    """First/last board square for each region. Shared stretches use the typical path."""
    spans: dict[str, dict] = {}

    def record(path: list[dict]) -> None:
        pos = 1
        for r in path:
            n = r["tiles"] if r["kind"] == "strip" else 1
            if n <= 0:
                continue
            rid = r["region_id"]
            if rid not in spans:
                spans[rid] = {
                    "at": pos,
                    "thru": pos + n - 1,
                    "stretch": r.get("label") or rid,
                }
            pos += n

    record(walk_path(layout))
    record(walk_path(layout, {"edu": "gated"}))
    record(walk_path(layout, {"edu": "gated", "grad_fork": "gated"}))
    for r in layout:
        if r["kind"] != "strip" or r["tiles"] <= 0:
            continue
        g = r.get("group") or ""
        if not g:
            continue
        pair = groups(layout)[g]
        other = next((s for s in pair if s["region_id"] != r["region_id"]), None)
        if other and other["region_id"] in spans and r["region_id"] not in spans:
            at = spans[other["region_id"]]["at"]
            spans[r["region_id"]] = {
                "at": at,
                "thru": at + r["tiles"] - 1,
                "stretch": r.get("label") or r["region_id"],
            }
    return spans


def ptag(r: dict) -> str:
    if r["kind"] != "strip":
        return ""
    return f" ({r['paydays']}P)"


def node_text(r: dict) -> str:
    rid = r["region_id"]
    label = r.get("label") or rid
    if r["kind"] == "stop":
        return f"{rid}[{label} STOP]"
    if r["kind"] == "fork":
        return f"{rid}{{{label}?}}"
    return f"{rid}[{label} {r['tiles']}{ptag(r)}]"


def mermaid(layout: list[dict]) -> str:
    lines = ["```mermaid", "flowchart TD"]
    declared = set()
    for r in layout:
        if r["kind"] == "strip" and r["tiles"] == 0:
            continue
        if r["region_id"] not in declared:
            lines.append(f"  {node_text(r)}")
            declared.add(r["region_id"])
    for i, r in enumerate(layout):
        if r["kind"] == "strip" and r["tiles"] == 0:
            continue
        for dest, lab in outgoing(layout, r, i):
            if not dest or dest == r["region_id"]:
                continue
            if lab:
                lines.append(f"  {r['region_id']} -->|{lab}| {dest}")
            else:
                lines.append(f"  {r['region_id']} --> {dest}")
    lines.append("```")
    return "\n".join(lines)


def derived_markdown(layout: list[dict], slots: list[dict]) -> str:
    path = typical_path(layout)
    path_regions = {r["region_id"] for r in path}
    path_slots = [s for s in slots if s["region"] in path_regions]
    fork_ids = {
        r["region_id"]
        for r in layout
        if r["kind"] == "strip" and r.get("group") and r["tiles"] > 0
    }
    spine_tiles = sum(
        r["tiles"] for r in path
        if r["kind"] == "strip" and not r.get("group")
    )
    spine_between = sum(
        r["tiles"] for r in path
        if r["kind"] == "strip" and not r.get("group") and r["region_id"] != "youth"
    )
    fork_tiles = sum(
        r["tiles"] for r in path
        if r["kind"] == "strip" and r.get("group")
    )
    stops = sum(1 for r in path if r["kind"] in ("stop", "fork"))
    walked = spine_tiles + fork_tiles + stops
    actions = sum(1 for s in path_slots if s["type"] == "action")
    paydays = sum(1 for s in path_slots if s["type"] == "payday")
    all_fork = sum(r["tiles"] for r in layout if r["kind"] == "strip" and r.get("group"))
    share = fork_tiles / (spine_tiles + fork_tiles) if (spine_tiles + fork_tiles) else 0

    fork_rows = []
    for r in layout:
        if r["kind"] != "fork":
            continue
        pair = groups(layout)[r["group"]]
        gated = next((s for s in pair if not s["typical"]), pair[0])
        open_side = next((s for s in pair if s is not gated), pair[1])
        if gated["tiles"] == open_side["tiles"]:
            length = str(gated["tiles"])
        else:
            length = f"{gated['tiles']} / {open_side['tiles']}"
        gp = gated["paydays"]
        op = open_side["paydays"]
        pay = str(gp) if gp == op else f"{gp} / {op}"
        fork_rows.append(
            f"| {r.get('label') or r['region_id']} | {length} | {pay} | "
            f"`{gated['region_id']}` | `{gated.get('gate') or ''}` | "
            f"`{open_side['region_id']}` |"
        )

    seq = ["| After | Tiles | Paydays | Then |", "| --- | --- | --- | --- |"]
    last = "Start"
    i = 0
    while i < len(layout):
        r = layout[i]
        if r["kind"] == "stop" and r["region_id"] == "start":
            i += 1
            continue
        if r["kind"] == "fork":
            pair = groups(layout)[r["group"]]
            names = " **or** ".join(
                f"{p.get('label')} **{p['tiles']}** ({p['paydays']}P)"
                if p["tiles"] else (p.get("label") or "skip")
                for p in pair
            )
            i += 1
            while i < len(layout) and layout[i].get("group") == r.get("group"):
                i += 1
            then = "—"
            joins = {(p.get("join") or "") for p in pair}
            if len(joins) == 1 and i < len(layout) and layout[i]["kind"] in ("stop", "fork"):
                kind = "STOP" if layout[i]["kind"] == "stop" else "fork"
                then = f"{layout[i].get('label')} {kind}"
            last = r.get("label") or r["region_id"]
            pays = " / ".join(str(p["paydays"]) for p in pair)
            seq.append(f"| {last} | {names} | {pays} | {then} |")
            continue
        if r["kind"] == "strip" and not r.get("group") and r["tiles"] > 0:
            then = "—"
            if i + 1 < len(layout) and layout[i + 1]["kind"] in ("stop", "fork"):
                nxt = layout[i + 1]
                kind = "STOP" if nxt["kind"] == "stop" else "fork"
                then = f"{nxt.get('label')} {kind}"
            seq.append(
                f"| {last} | **{r['tiles']}** {r.get('label') or ''} "
                f"| **{r['paydays']}** | {then} |"
            )
            last = r.get("label") or r["region_id"]
            i += 1
            continue
        if r["kind"] == "stop":
            last = r.get("label") or r["region_id"]
        i += 1

    stop_rows = ["| region_id | Event | Who |", "| --- | --- | --- |"]
    for r in layout:
        if r["kind"] in ("stop", "fork"):
            who = "typical path" if r["typical"] else "college path only"
            stop_rows.append(
                f"| `{r['region_id']}` | {r.get('label') or r['region_id']} | {who} |"
            )

    spans = region_spans(layout)
    progress = [
        "| at | thru | region | stretch |",
        "| --- | --- | --- | --- |",
    ]
    for rid, sp in sorted(
        spans.items(), key=lambda kv: (kv[1]["at"], kv[1]["thru"], kv[0])
    ):
        progress.append(
            f"| {sp['at']} | {sp['thru']} | `{rid}` | {sp['stretch']} |"
        )

    fill = ["1. Write cards against a `region_id` from the layout table. "
            "Sort `outcomes.csv` by `at` — that is how far along the board "
            "the stretch sits."]
    n = 2
    for r in layout:
        if r["kind"] == "strip" and r["tiles"] > 0:
            sp = spans.get(r["region_id"], {})
            rng = (
                f"squares **{sp['at']}–{sp['thru']}**, "
                if sp else ""
            )
            fill.append(
                f"{n}. `{r['region_id']}` — {rng}{r['tiles']} tiles, "
                f"**{r['paydays']}P** ({r.get('label') or ''})"
            )
            n += 1

    lines = [
        "## Walked length",
        "",
        "You only walk **one** side of each fork. Numbers below follow the "
        "open / typical (no-school) path. **P** = payday tiles in that strip.",
        "",
        "| Strip | Tiles | Paydays |",
        "| --- | --- | --- |",
    ]
    for r in path:
        if r["kind"] != "strip":
            continue
        if r.get("group"):
            other = next(
                (s for s in groups(layout)[r["group"]] if s["region_id"] != r["region_id"]),
                None,
            )
            if other and other["tiles"] != r["tiles"]:
                lines.append(
                    f"| {other.get('label')} **{other['tiles']}** ({other['paydays']}P) "
                    f"**or** {r.get('label')} **{r['tiles']}** | — | "
                    f"{other['paydays']} / {r['paydays']} |"
                )
            elif other:
                lines.append(
                    f"| {other.get('label')} **or** {r.get('label')} | {r['tiles']} | {r['paydays']} |"
                )
            else:
                lines.append(
                    f"| {r.get('label') or r['region_id']} | {r['tiles']} | {r['paydays']} |"
                )
        elif r["region_id"].startswith("to_") or "spine" in (r.get("label") or "").lower():
            continue
        else:
            lines.append(
                f"| {r.get('label') or r['region_id']} | {r['tiles']} | {r['paydays']} |"
            )
    lines += [
        f"| Spine between events | {spine_between} | "
        f"{sum(r['paydays'] for r in path if r['kind']=='strip' and not r.get('group') and r['region_id']!='youth')} |",
        f"| Stops / fork tiles | {stops} | 0 |",
        f"| **Typical path** | **~{walked} squares** | **{paydays}** |",
        "",
        f"Forks are **{fork_tiles} tiles** of a ~{spine_tiles + fork_tiles}-tile "
        f"walked path (**~{share:.0%}** of non-stop tiles; "
        f"{all_fork} tiles exist across both sides). "
        f"**{paydays} payday tiles** on the typical (no-school) path. "
        "College has **0** paydays until after the Career stop. Grad is a "
        "college-only spur near the end of `college`. Stat-gated forks add no paydays.",
        "",
        f"~{actions} action slots × 30% land rate ≈ "
        f"**~{round(actions * 0.30)} action landings** on a 1–6 spinner.",
        "",
        "Spinner 1–6, land-only on action/outcome, paydays pay on pass, stops "
        "always halt — unchanged. Seasons are **cosmetic only**.",
        "",
        "## Sequence",
        "",
        "Tiles listed are the **shared spine** unless marked as a split. "
        "Paydays are the count on that stretch.",
        "",
        *seq,
        "",
        "## Topology",
        "",
        mermaid(layout),
        "",
        "Strip labels show tile count and payday count `(nP)`. Seasons on the "
        "layout table are scenery tags for the UI. They do not choose cards.",
        "",
        "## Forks",
        "",
        "Qualify → choose gated or open. Fail → open only. Stat-gated forks "
        "are the same length, **no extra paydays**, **roughly equal money**. "
        "College vs no-school: no-school is shorter, takes a job at University, "
        "and has **2 paydays**; college is longer with none, then a **college-only** "
        "Career stop. Grad splits near the end of college — skip it or walk the "
        "short `grad` spur, then Career, then merge into **early career** with "
        "no-school. The gated side leans its actions at the required stat.",
        "",
        "| Fork | Length | Paydays | Gated side | Gate | Open side |",
        "| --- | --- | --- | --- | --- | --- |",
        *fork_rows,
        "",
        "No-school players never see `fork_grad` or the Career stop. They join "
        "`early_career` after `work`.",
        "",
        "## Stops, in order",
        "",
        *stop_rows,
        "",
        "Scripts: [doc 04](../../04-life-events.md).",
        "",
        "## How far",
        "",
        "`at` / `thru` are the first and last squares of that stretch on the "
        "path that walks it. Shared stretches use the typical (no-school) path. "
        "College and no-school both start at the same square (right after "
        "University). Cards shuffle inside the stretch unless `slot_id` pins "
        "one square. Sort `outcomes.csv` by `at` when writing.",
        "",
        *progress,
        "",
        "## Region fill order",
        "",
        "Each strip wants at least as many action/outcome cards as slots of that "
        "type. 2× is better so games don't repeat. Pin a card with `slot_id` if "
        "that square should always say the same thing. `py tools/gen_board_slots.py` "
        "pads `outcomes.csv` with blank rows up to the outcome-slot count, and "
        "stamps `at` / `thru` / `stretch` on both `outcomes.csv` and "
        "`actions.csv`.",
        "",
        *fill,
    ]
    return "\n".join(lines)


def replace_derived(md: str, body: str) -> str:
    if BEGIN not in md or END not in md:
        raise SystemExit(f"board.md needs {BEGIN} … {END} markers")
    start = md.index(BEGIN)
    end = md.index(END) + len(END)
    return md[:start] + BEGIN + "\n\n" + body.rstrip() + "\n\n" + END + md[end:]


def write_slots(slots: list[dict]) -> None:
    fields = [
        "slot_id", "region", "seq", "type", "season",
        "stop_event", "gate", "notes",
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(slots)


def next_id(prefix: str, used: set[str]) -> str:
    n = 1
    while True:
        cand = f"{prefix}{n:02d}"
        if cand not in used:
            return cand
        n += 1


def prefix_for(region: str, existing_ids: list[str]) -> str:
    known = OUTCOME_PREFIX.get(region)
    for oid in existing_ids:
        m = re.match(r"^([a-z0-9]+-o)\d+$", oid)
        if m:
            return m.group(1)
    if known:
        return known
    slug = re.sub(r"[^a-z0-9]", "", region)[:4] or "x"
    return f"{slug}-o"


OUTCOME_FIELDS = [
    "author", "at", "thru", "stretch", "id", "region", "slot_id",
    "money", "karma", "text", "gates", "tags", "notes",
]
ACTION_FIELDS = [
    "at", "thru", "stretch", "id", "region", "slot_id",
    "pair", "good_stat", "bad_stat", "X", "good", "bad",
    "good_money", "bad_money", "gates", "notes",
]


def read_tile_csv(path: Path) -> list[dict]:
    raw = path.read_bytes()
    text = None
    for enc in ("utf-8-sig", "utf-8", "cp1252"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    if text is None:
        raise SystemExit(f"could not decode {path}")
    rows = []
    for row in csv.DictReader(io.StringIO(text)):
        if not (row.get("id") or "").strip() and not (row.get("region") or "").strip():
            continue
        region = (row.get("region") or "").strip()
        row["region"] = REGION_RENAME.get(region, region)
        rows.append(row)
    return rows


def stamp_progress(row: dict, spans: dict[str, dict]) -> dict:
    region = row.get("region") or ""
    sp = spans.get(region, {})
    row["at"] = sp.get("at", "")
    row["thru"] = sp.get("thru", "")
    row["stretch"] = sp.get("stretch", "")
    if "author" in row:
        row["author"] = (row.get("author") or "").strip()
    return row


def sort_by_progress(rows: list[dict]) -> None:
    def as_int(v) -> int:
        return int(v) if str(v or "").isdigit() else 0

    rows.sort(key=lambda r: (
        as_int(r.get("at")),
        as_int(r.get("thru")),
        r.get("region") or "",
        r.get("id") or "",
    ))


def write_tile_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def stamp_actions(layout: list[dict]) -> None:
    if not ACTIONS.exists():
        return
    spans = region_spans(layout)
    rows = read_tile_csv(ACTIONS)
    for row in rows:
        stamp_progress(row, spans)
    sort_by_progress(rows)
    write_tile_csv(ACTIONS, ACTION_FIELDS, rows)
    print(f"actions.csv {len(rows)} rows; stamped at/thru/stretch")


def pad_outcomes(slots: list[dict], layout: list[dict]) -> None:
    needed: dict[str, int] = {}
    for s in slots:
        if s["type"] == "outcome":
            needed[s["region"]] = needed.get(s["region"], 0) + 1
    if not OUTCOMES.exists():
        return
    spans = region_spans(layout)
    rows = read_tile_csv(OUTCOMES)
    for row in rows:
        stamp_progress(row, spans)
    by_region: dict[str, list[dict]] = {}
    used_ids: set[str] = set()
    for row in rows:
        by_region.setdefault(row["region"], []).append(row)
        if row.get("id"):
            used_ids.add(row["id"])
    added = []
    for region, count in sorted(needed.items()):
        have = by_region.get(region, [])
        missing = count - len(have)
        if missing <= 0:
            continue
        prefix = prefix_for(region, [r.get("id") or "" for r in have])
        for _ in range(missing):
            oid = next_id(prefix, used_ids)
            used_ids.add(oid)
            blank = {k: "" for k in OUTCOME_FIELDS}
            blank["id"] = oid
            blank["region"] = region
            stamp_progress(blank, spans)
            rows.append(blank)
            added.append(oid)
    sort_by_progress(rows)
    write_tile_csv(OUTCOMES, OUTCOME_FIELDS, rows)
    print(f"outcomes.csv {len(rows)} rows; added {len(added)} blanks")


def assert_actions_roundtrip() -> None:
    """Refuse to run if actions.csv has columns this script would drop.

    write_tile_csv uses extrasaction=ignore, so a new column disappears
    the moment stamp_actions rewrites the file. See docs/00-agent-handoff.md.
    """
    if not ACTIONS.exists():
        return
    rows = read_tile_csv(ACTIONS)
    if not rows:
        return
    extras = sorted(k for k in rows[0] if k and k not in ACTION_FIELDS)
    if extras:
        raise SystemExit(
            "Refusing to run. actions.csv has columns ACTION_FIELDS does not "
            "round-trip, and stamp_actions() would delete them: "
            + ", ".join(extras)
            + ". Update ACTION_FIELDS in tools/gen_board_slots.py first. "
            "See docs/00-agent-handoff.md."
        )


def main() -> None:
    assert_actions_roundtrip()
    md = BOARD_MD.read_text(encoding="utf-8")
    layout = parse_layout(md)
    slots = build_slots(layout)
    write_slots(slots)
    pad_outcomes(slots, layout)
    stamp_actions(layout)
    body = derived_markdown(layout, slots)
    BOARD_MD.write_text(replace_derived(md, body), encoding="utf-8")

    path = typical_path(layout)
    path_ids = {r["region_id"] for r in path}
    path_slots = [s for s in slots if s["region"] in path_ids]
    fork_ids = {
        r["region_id"] for r in layout
        if r["kind"] == "strip" and r.get("group")
    }
    spine = sum(
        1 for s in path_slots
        if s["type"] not in ("stop", "fork") and s["region"] not in fork_ids
    )
    fork = sum(1 for s in path_slots if s["region"] in fork_ids)
    print(f"wrote {len(slots)} slots to {OUT}")
    print(f"open-path squares {len(path_slots)}")
    print(
        f"  spine tiles {spine}  fork tiles {fork}  "
        f"stops {sum(1 for s in path_slots if s['type'] in ('stop','fork'))}"
    )
    print(
        f"  actions {sum(1 for s in path_slots if s['type']=='action')}  "
        f"paydays {sum(1 for s in path_slots if s['type']=='payday')}  "
        f"fork share {fork / (spine + fork) if (spine + fork) else 0:.0%}"
    )


if __name__ == "__main__":
    main()
