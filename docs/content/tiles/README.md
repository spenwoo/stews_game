# Tile database

This folder is the working database for every square a player can land on.
Author here, not in `data_files/` (that folder is user-owned uploads).

| File | What it is |
| --- | --- |
| [board.md](board.md) | Layout source: change `tiles` here, then regenerate |
| [board-slots.csv](board-slots.csv) | Generated square list. Do not hand-edit |
| [actions.csv](actions.csv) | Action-tile text (two options, hidden ±X) |
| [outcomes.csv](outcomes.csv) | Outcome-tile text (no choice) |
| [../action-tiles.md](../action-tiles.md) | Voice rules (the CSV is the list) |
| [../outcome-tiles.md](../outcome-tiles.md) | Voice rules (the CSV is the list) |

---

## How to add action / outcome cards

You do **not** need to download these CSVs, edit a copy, and reupload.

They already live in this repo. Edit them in place:

1. Open `docs/content/tiles/actions.csv` or `outcomes.csv` (Cursor, Excel, or
   Google Sheets).
2. Add a row. Set `region` to a `region_id` from the layout table in
   [board.md](board.md) (`youth`, `college`, `to_marriage`, `lone`, …).
   In both CSVs, sort by `at` to see how far along the board that stretch
   sits — `to_child1` is a number, not a name you have to remember.
3. Leave `slot_id` blank unless this card must always sit on one square
   (`youth-04`). Blank = shuffled inside that region only.
4. Save the file back over the same path. Excel: **CSV UTF-8**. Keep the
   header row. Money may be written as `2000`, `2,000`, or `(2,000)` for
   negatives — all fine while authoring.

If you prefer a spreadsheet on another machine, copy the CSV out, edit, and
save it back on top of the same file in this folder. Do not put tile text in
`data_files/` — that folder is for your Excel source sheets, not this list.

To change **how many** squares a region has, edit the layout table in
[board.md](board.md) and run:

```
py tools/gen_board_slots.py
```

---

## How a card gets onto the board

1. The board is a list of **slots** (`board-slots.csv`), generated from
   [board.md](board.md). Each slot has a `type` (`action`, `outcome`,
   `payday`, `stop`, `fork`) and a `region`.
2. At game start, each action / outcome slot is filled from the matching CSV:
   - If a card's `slot_id` equals this square, that card is pinned here.
   - Otherwise the square draws an unused card whose `region` matches.
   Gated cards (`married`, `parent`, `no_children`, `grad`) only draw if
   that flag is on.
3. Cards never jump regions. Youth squares only get `youth` cards. A
   `to_house1` card cannot appear in `youth`.
4. **Season does not affect draws.** The season column on slots is a scenery
   tag for the UI (summer → fall → winter → spring).
5. **Payday** slots have no text box. Land or pass: collect salary (after
   the Career stop).
6. **Stop** / **fork** slots always halt. Scripts live in
   [doc 04](../../04-life-events.md) and [family.md](../family.md).

Two games on the same map can shuffle differently inside a region. The
*shape* is fixed; unpinned sentences are not.

---

## CSV columns

### actions.csv

| column | meaning |
| --- | --- |
| at | First board square of this stretch (1 = Start). Sort by this. |
| thru | Last board square of this stretch |
| stretch | Readable name (`Youth`, `Spine to House I`, …) |
| id | Stable handle. Never reuse. |
| region | `region_id` from [board.md](board.md). Required. The engine key. |
| slot_id | Blank = shuffle in the region. Or pin to one square (`youth-04`). |
| pair | `same` or `split` |
| good_stat / bad_stat | brains / brawn / buds |
| X | Magnitude, default 10 |
| good / bad | Player-facing sentences |
| good_money / bad_money | Cash delta (negative = cost) |
| gates | blank, `married`, `parent`, `no_children`, `grad` |
| notes | Design intent, not player-facing |

Hidden until after the pick: stats, signs, amounts. Good always raises;
bad always lowers. See [action-tiles.md](../action-tiles.md).

### outcomes.csv

| column | meaning |
| --- | --- |
| author | `user` (yours) or `agent` (temporary fill) |
| at | First board square of this stretch (1 = Start). Sort by this. |
| thru | Last board square of this stretch |
| stretch | Readable name (`Youth`, `Spine to House I`, …) |
| id | Stable handle |
| region | `region_id` from [board.md](board.md). Required. The engine key. |
| slot_id | Blank = shuffle in the region. Or pin to one square. |
| money | Cash delta |
| karma | Karma delta |
| text | One-liner |
| gates | blank or `married` / `parent` / `no_children` / `grad` |
| tags | optional `health` |
| notes | Design intent |

`at` / `thru` / `stretch` on both CSVs are stamped by
`py tools/gen_board_slots.py` from the layout. Do not hand-edit them —
change the layout table instead. Shared stretches use the typical
(no-school) path. College and no-school both start at the same square
(right after University). Cards shuffle anywhere inside `at`–`thru`
unless `slot_id` pins one square.

Money ladder: $0 / ±$2k / ±$5k / ±$10k / ±$25k / ±$40k.

### board-slots.csv

Generated. Do not hand-edit.

| column | meaning |
| --- | --- |
| slot_id | Unique square id (`youth-01`, `house1`, …) |
| region | `region_id` this square belongs to |
| seq | 1…n along that strip (0 on stops) |
| type | action / outcome / payday / stop / fork |
| season | Cosmetic UI tag only |
| stop_event | Life-event id if type is stop/fork |
| gate | Who may walk this strip |
| notes | |

---

## Authoring a new card

1. Add a row to `actions.csv` or `outcomes.csv`.
2. Set `region` to the life-stage strip you want (see [board.md](board.md)).
3. Keep one effect. Don't put two jokes in one box.
4. On a **stat-gated** fork, lean the *gated* side toward that stat
   (`same` pairs on the gate stat). Keep money EV close to the open side.
5. Fill until each region has at least as many cards as slots of that type.
   2× is better so games don't repeat.

Youth / college / work / grad already have a real outcome draft. Running
`py tools/gen_board_slots.py` adds blank outcome rows for every other
region up to that region's outcome-slot count — fill those in.
