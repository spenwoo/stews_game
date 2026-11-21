# Board map

A long **spine** with six short detours that split and rejoin. Most of the
board is the shared route. If you qualify for a gated side you **choose**;
if you don't, you take the open side.

**Seasons are cosmetic.** Summer → fall → winter → spring is scenery for the
final UI. Season never picks a card and never changes a rule.

Card text: [actions.csv](actions.csv), [outcomes.csv](outcomes.csv). How
cards attach to squares: [README.md](README.md).

---

## How to change the layout

The table below is the source. `board-slots.csv` is generated from it.

1. Change a `tiles` (or `paydays`) number. Add or remove a **strip** row
   if a region should grow or shrink as a whole.
2. Keep both sides of a stat-gated `group` the same length. College /
   no-school and the grad spur may differ.
3. `join` is where that strip goes next when it is not the next row
   (no-school skips the Career stop and meets college at `early_career`).
4. Run:

```
py tools/gen_board_slots.py
```

That rewrites `board-slots.csv`, pads blank outcome rows, and refreshes the
derived map (walked length, sequence, mermaid). Do not hand-edit those, or
`board-slots.csv`.

`kind`: `stop` (always halt), `fork` (halt and pick a side), `strip`
(walkable squares). `typical` = yes marks the open / default side used
for length counts. `paydays` = how many payday tiles sit on that strip
(shown as `(nP)` on the map). `cosmetic` is the UI season. `gate` is who
may walk a strip.

---

## Layout source

| region_id | kind | tiles | paydays | group | cosmetic | gate | typical | event | label | join |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| start | stop | 0 | 0 | | summer | | yes | start | Start | |
| youth | strip | 19 | 0 | | summer | | yes | | Youth | |
| uni | fork | 0 | 0 | edu | summer | | yes | university | University | |
| college | strip | 18 | 0 | edu | summer | chose_college | no | | College | fork_grad |
| work | strip | 12 | 2 | edu | summer | chose_nocollege | yes | | No-school | early_career |
| fork_grad | fork | 0 | 0 | grad_fork | summer | | no | fork_grad | Grad school | |
| grad | strip | 9 | 0 | grad_fork | summer | has_undergrad | no | | Grad | career |
| skip_grad | strip | 0 | 0 | grad_fork | summer | none | yes | | Skip grad | career |
| career | stop | 0 | 0 | | fall | | no | career | Career | early_career |
| early_career | strip | 9 | 0 | | fall | | yes | | Early career | |
| to_marriage | strip | 36 | 2 | | fall | | yes | | Spine to marriage | |
| marriage | stop | 0 | 0 | | fall | | yes | marriage | Marriage |
| fork_lone | fork | 0 | 0 | lone_fork | fall | | yes | fork_lone | Buds -25 |
| lone | strip | 16 | 0 | lone_fork | fall | buds_lte_neg25 | no | | Lone |
| open_lone | strip | 16 | 0 | lone_fork | fall | none | yes | | Open lone |
| to_house1 | strip | 25 | 1 | | fall | | yes | | Spine to House I |
| house1 | stop | 0 | 0 | | fall | | yes | house_1 | House I |
| to_brawn | strip | 8 | 0 | | fall | | yes | | Spine to Brawn |
| fork_brawn | fork | 0 | 0 | brawn_fork | fall | | yes | fork_brawn | Brawn +25 |
| brawn | strip | 16 | 0 | brawn_fork | fall | brawn_gte_25 | no | | Brawn |
| open_brawn | strip | 16 | 0 | brawn_fork | fall | none | yes | | Open brawn |
| to_child1 | strip | 31 | 2 | | winter | | yes | | Spine to Children I |
| child1 | stop | 0 | 0 | | winter | | yes | children_1 | Children I |
| fork_scholar | fork | 0 | 0 | scholar_fork | winter | | yes | fork_scholar | Brains +75 |
| scholar | strip | 16 | 0 | scholar_fork | winter | brains_gte_75 | no | | Scholar |
| open_scholar | strip | 16 | 0 | scholar_fork | winter | none | yes | | Open scholar |
| to_house2 | strip | 13 | 1 | | winter | | yes | | Spine to House II |
| house2 | stop | 0 | 0 | | winter | | yes | house_2 | House II |
| to_child2 | strip | 15 | 1 | | winter | | yes | | Spine to Children II |
| child2 | stop | 0 | 0 | | winter | | yes | children_2 | Children II |
| to_house3 | strip | 11 | 0 | | winter | | yes | | Spine to House III |
| house3 | stop | 0 | 0 | | winter | | yes | house_3 | House III |
| to_social | strip | 9 | 0 | | winter | | yes | | Spine to social |
| fork_social | fork | 0 | 0 | social_fork | winter | | yes | fork_social | Buds +50 |
| social | strip | 14 | 0 | social_fork | winter | buds_gte_50 | no | | Social |
| open_social | strip | 14 | 0 | social_fork | winter | none | yes | | Open social |
| to_child3 | strip | 26 | 1 | | winter | | yes | | Spine to Children III |
| child3 | stop | 0 | 0 | | winter | | yes | children_3 | Children III |
| to_midlife | strip | 12 | 1 | | winter | | yes | | Spine to mid-life |
| midlife | stop | 0 | 0 | | winter | | yes | midlife | Mid-life |
| to_house4 | strip | 20 | 1 | | spring | | yes | | Spine to House IV |
| house4 | stop | 0 | 0 | | spring | | yes | house_4 | House IV |
| to_retire | strip | 38 | 2 | | spring | | yes | | Spine to retirement |
| retire | stop | 0 | 0 | | spring | | yes | retirement | Retirement |

---

## How cards land

Every action/outcome square belongs to one `region_id`. Cards in the CSVs
use that same id. Two ways to fill a square:

| `slot_id` on the card | What happens |
| --- | --- |
| blank | Shuffled among leftover squares of that type **in the same region** |
| filled (e.g. `youth-04`) | That exact square always gets this card |

So tiles always match the life stage. They are never drawn from the whole
board. Leave `slot_id` blank unless you want a classic Life-style pinned
square ("this space is always the used-car lemon").

Payday / stop / fork squares have no card text.

<!-- BEGIN DERIVED -->

## Walked length

You only walk **one** side of each fork. Numbers below follow the open / typical (no-school) path. **P** = payday tiles in that strip.

| Strip | Tiles | Paydays |
| --- | --- | --- |
| Youth | 19 | 0 |
| College **18** (0P) **or** No-school **12** | — | 0 / 2 |
| Early career | 9 | 0 |
| Lone **or** Open lone | 16 | 0 |
| Brawn **or** Open brawn | 16 | 0 |
| Scholar **or** Open scholar | 16 | 0 |
| Social **or** Open social | 14 | 0 |
| Spine between events | 253 | 12 |
| Stops / fork tiles | 16 | 0 |
| **Typical path** | **~362 squares** | **14** |

Forks are **74 tiles** of a ~346-tile walked path (**~21%** of non-stop tiles; 163 tiles exist across both sides). **14 payday tiles** on the typical (no-school) path. College has **0** paydays until after the Career stop. Grad is a college-only spur near the end of `college`. Stat-gated forks add no paydays.

~170 action slots × 30% land rate ≈ **~51 action landings** on a 1–6 spinner.

Spinner 1–6, land-only on action/outcome, paydays pay on pass, stops always halt — unchanged. Seasons are **cosmetic only**.

## Sequence

Tiles listed are the **shared spine** unless marked as a split. Paydays are the count on that stretch.

| After | Tiles | Paydays | Then |
| --- | --- | --- | --- |
| Start | **19** Youth | **0** | University fork |
| University | College **18** (0P) **or** No-school **12** (2P) | 0 / 2 | — |
| Grad school | Grad **9** (0P) **or** Skip grad | 0 / 0 | Career STOP |
| Career | **9** Early career | **0** | — |
| Early career | **36** Spine to marriage | **2** | Marriage STOP |
| Buds -25 | Lone **16** (0P) **or** Open lone **16** (0P) | 0 / 0 | — |
| Buds -25 | **25** Spine to House I | **1** | House I STOP |
| House I | **8** Spine to Brawn | **0** | Brawn +25 fork |
| Brawn +25 | Brawn **16** (0P) **or** Open brawn **16** (0P) | 0 / 0 | — |
| Brawn +25 | **31** Spine to Children I | **2** | Children I STOP |
| Brains +75 | Scholar **16** (0P) **or** Open scholar **16** (0P) | 0 / 0 | — |
| Brains +75 | **13** Spine to House II | **1** | House II STOP |
| House II | **15** Spine to Children II | **1** | Children II STOP |
| Children II | **11** Spine to House III | **0** | House III STOP |
| House III | **9** Spine to social | **0** | Buds +50 fork |
| Buds +50 | Social **14** (0P) **or** Open social **14** (0P) | 0 / 0 | — |
| Buds +50 | **26** Spine to Children III | **1** | Children III STOP |
| Children III | **12** Spine to mid-life | **1** | Mid-life STOP |
| Mid-life | **20** Spine to House IV | **1** | House IV STOP |
| House IV | **38** Spine to retirement | **2** | Retirement STOP |

## Topology

```mermaid
flowchart TD
  start[Start STOP]
  youth[Youth 19 (0P)]
  uni{University?}
  college[College 18 (0P)]
  work[No-school 12 (2P)]
  fork_grad{Grad school?}
  grad[Grad 9 (0P)]
  career[Career STOP]
  early_career[Early career 9 (0P)]
  to_marriage[Spine to marriage 36 (2P)]
  marriage[Marriage STOP]
  fork_lone{Buds -25?}
  lone[Lone 16 (0P)]
  open_lone[Open lone 16 (0P)]
  to_house1[Spine to House I 25 (1P)]
  house1[House I STOP]
  to_brawn[Spine to Brawn 8 (0P)]
  fork_brawn{Brawn +25?}
  brawn[Brawn 16 (0P)]
  open_brawn[Open brawn 16 (0P)]
  to_child1[Spine to Children I 31 (2P)]
  child1[Children I STOP]
  fork_scholar{Brains +75?}
  scholar[Scholar 16 (0P)]
  open_scholar[Open scholar 16 (0P)]
  to_house2[Spine to House II 13 (1P)]
  house2[House II STOP]
  to_child2[Spine to Children II 15 (1P)]
  child2[Children II STOP]
  to_house3[Spine to House III 11 (0P)]
  house3[House III STOP]
  to_social[Spine to social 9 (0P)]
  fork_social{Buds +50?}
  social[Social 14 (0P)]
  open_social[Open social 14 (0P)]
  to_child3[Spine to Children III 26 (1P)]
  child3[Children III STOP]
  to_midlife[Spine to mid-life 12 (1P)]
  midlife[Mid-life STOP]
  to_house4[Spine to House IV 20 (1P)]
  house4[House IV STOP]
  to_retire[Spine to retirement 38 (2P)]
  retire[Retirement STOP]
  start --> youth
  youth --> uni
  uni -->|College| college
  uni -->|No-school| work
  college --> fork_grad
  work --> early_career
  fork_grad -->|yes: choose| grad
  fork_grad -->|no, or decline| career
  grad --> career
  career --> early_career
  early_career --> to_marriage
  to_marriage --> marriage
  marriage --> fork_lone
  fork_lone -->|yes: choose| lone
  fork_lone -->|no, or decline| open_lone
  lone --> to_house1
  open_lone --> to_house1
  to_house1 --> house1
  house1 --> to_brawn
  to_brawn --> fork_brawn
  fork_brawn -->|yes: choose| brawn
  fork_brawn -->|no, or decline| open_brawn
  brawn --> to_child1
  open_brawn --> to_child1
  to_child1 --> child1
  child1 --> fork_scholar
  fork_scholar -->|yes: choose| scholar
  fork_scholar -->|no, or decline| open_scholar
  scholar --> to_house2
  open_scholar --> to_house2
  to_house2 --> house2
  house2 --> to_child2
  to_child2 --> child2
  child2 --> to_house3
  to_house3 --> house3
  house3 --> to_social
  to_social --> fork_social
  fork_social -->|yes: choose| social
  fork_social -->|no, or decline| open_social
  social --> to_child3
  open_social --> to_child3
  to_child3 --> child3
  child3 --> to_midlife
  to_midlife --> midlife
  midlife --> to_house4
  to_house4 --> house4
  house4 --> to_retire
  to_retire --> retire
```

Strip labels show tile count and payday count `(nP)`. Seasons on the layout table are scenery tags for the UI. They do not choose cards.

## Forks

Qualify → choose gated or open. Fail → open only. Stat-gated forks are the same length, **no extra paydays**, **roughly equal money**. College vs no-school: no-school is shorter, takes a job at University, and has **2 paydays**; college is longer with none, then a **college-only** Career stop. Grad splits near the end of college — skip it or walk the short `grad` spur, then Career, then merge into **early career** with no-school. The gated side leans its actions at the required stat.

| Fork | Length | Paydays | Gated side | Gate | Open side |
| --- | --- | --- | --- | --- | --- |
| University | 18 / 12 | 0 / 2 | `college` | `chose_college` | `work` |
| Grad school | 9 / 0 | 0 | `grad` | `has_undergrad` | `skip_grad` |
| Buds -25 | 16 | 0 | `lone` | `buds_lte_neg25` | `open_lone` |
| Brawn +25 | 16 | 0 | `brawn` | `brawn_gte_25` | `open_brawn` |
| Brains +75 | 16 | 0 | `scholar` | `brains_gte_75` | `open_scholar` |
| Buds +50 | 14 | 0 | `social` | `buds_gte_50` | `open_social` |

No-school players never see `fork_grad` or the Career stop. They join `early_career` after `work`.

## Stops, in order

| region_id | Event | Who |
| --- | --- | --- |
| `start` | Start | typical path |
| `uni` | University | typical path |
| `fork_grad` | Grad school | college path only |
| `career` | Career | college path only |
| `marriage` | Marriage | typical path |
| `fork_lone` | Buds -25 | typical path |
| `house1` | House I | typical path |
| `fork_brawn` | Brawn +25 | typical path |
| `child1` | Children I | typical path |
| `fork_scholar` | Brains +75 | typical path |
| `house2` | House II | typical path |
| `child2` | Children II | typical path |
| `house3` | House III | typical path |
| `fork_social` | Buds +50 | typical path |
| `child3` | Children III | typical path |
| `midlife` | Mid-life | typical path |
| `house4` | House IV | typical path |
| `retire` | Retirement | typical path |

Scripts: [doc 04](../../04-life-events.md).

## How far

`at` / `thru` are the first and last squares of that stretch on the path that walks it. Shared stretches use the typical (no-school) path. College and no-school both start at the same square (right after University). Cards shuffle inside the stretch unless `slot_id` pins one square. Sort `outcomes.csv` by `at` when writing.

| at | thru | region | stretch |
| --- | --- | --- | --- |
| 1 | 1 | `start` | Start |
| 2 | 20 | `youth` | Youth |
| 21 | 21 | `uni` | University |
| 22 | 33 | `work` | No-school |
| 22 | 39 | `college` | College |
| 34 | 42 | `early_career` | Early career |
| 40 | 40 | `fork_grad` | Grad school |
| 41 | 41 | `career` | Career |
| 41 | 49 | `grad` | Grad |
| 43 | 78 | `to_marriage` | Spine to marriage |
| 79 | 79 | `marriage` | Marriage |
| 80 | 80 | `fork_lone` | Buds -25 |
| 81 | 96 | `lone` | Lone |
| 81 | 96 | `open_lone` | Open lone |
| 97 | 121 | `to_house1` | Spine to House I |
| 122 | 122 | `house1` | House I |
| 123 | 130 | `to_brawn` | Spine to Brawn |
| 131 | 131 | `fork_brawn` | Brawn +25 |
| 132 | 147 | `brawn` | Brawn |
| 132 | 147 | `open_brawn` | Open brawn |
| 148 | 178 | `to_child1` | Spine to Children I |
| 179 | 179 | `child1` | Children I |
| 180 | 180 | `fork_scholar` | Brains +75 |
| 181 | 196 | `open_scholar` | Open scholar |
| 181 | 196 | `scholar` | Scholar |
| 197 | 209 | `to_house2` | Spine to House II |
| 210 | 210 | `house2` | House II |
| 211 | 225 | `to_child2` | Spine to Children II |
| 226 | 226 | `child2` | Children II |
| 227 | 237 | `to_house3` | Spine to House III |
| 238 | 238 | `house3` | House III |
| 239 | 247 | `to_social` | Spine to social |
| 248 | 248 | `fork_social` | Buds +50 |
| 249 | 262 | `open_social` | Open social |
| 249 | 262 | `social` | Social |
| 263 | 288 | `to_child3` | Spine to Children III |
| 289 | 289 | `child3` | Children III |
| 290 | 301 | `to_midlife` | Spine to mid-life |
| 302 | 302 | `midlife` | Mid-life |
| 303 | 322 | `to_house4` | Spine to House IV |
| 323 | 323 | `house4` | House IV |
| 324 | 361 | `to_retire` | Spine to retirement |
| 362 | 362 | `retire` | Retirement |

## Region fill order

Each strip wants at least as many action/outcome cards as slots of that type. 2× is better so games don't repeat. Pin a card with `slot_id` if that square should always say the same thing. `py tools/gen_board_slots.py` pads `outcomes.csv` with blank rows up to the outcome-slot count, and stamps `at` / `thru` / `stretch` on both `outcomes.csv` and `actions.csv`.

1. Write cards against a `region_id` from the layout table. Sort `outcomes.csv` by `at` — that is how far along the board the stretch sits.
2. `youth` — squares **2–20**, 19 tiles, **0P** (Youth)
3. `college` — squares **22–39**, 18 tiles, **0P** (College)
4. `work` — squares **22–33**, 12 tiles, **2P** (No-school)
5. `grad` — squares **41–49**, 9 tiles, **0P** (Grad)
6. `early_career` — squares **34–42**, 9 tiles, **0P** (Early career)
7. `to_marriage` — squares **43–78**, 36 tiles, **2P** (Spine to marriage)
8. `lone` — squares **81–96**, 16 tiles, **0P** (Lone)
9. `open_lone` — squares **81–96**, 16 tiles, **0P** (Open lone)
10. `to_house1` — squares **97–121**, 25 tiles, **1P** (Spine to House I)
11. `to_brawn` — squares **123–130**, 8 tiles, **0P** (Spine to Brawn)
12. `brawn` — squares **132–147**, 16 tiles, **0P** (Brawn)
13. `open_brawn` — squares **132–147**, 16 tiles, **0P** (Open brawn)
14. `to_child1` — squares **148–178**, 31 tiles, **2P** (Spine to Children I)
15. `scholar` — squares **181–196**, 16 tiles, **0P** (Scholar)
16. `open_scholar` — squares **181–196**, 16 tiles, **0P** (Open scholar)
17. `to_house2` — squares **197–209**, 13 tiles, **1P** (Spine to House II)
18. `to_child2` — squares **211–225**, 15 tiles, **1P** (Spine to Children II)
19. `to_house3` — squares **227–237**, 11 tiles, **0P** (Spine to House III)
20. `to_social` — squares **239–247**, 9 tiles, **0P** (Spine to social)
21. `social` — squares **249–262**, 14 tiles, **0P** (Social)
22. `open_social` — squares **249–262**, 14 tiles, **0P** (Open social)
23. `to_child3` — squares **263–288**, 26 tiles, **1P** (Spine to Children III)
24. `to_midlife` — squares **290–301**, 12 tiles, **1P** (Spine to mid-life)
25. `to_house4` — squares **303–322**, 20 tiles, **1P** (Spine to House IV)
26. `to_retire` — squares **324–361**, 38 tiles, **2P** (Spine to retirement)

<!-- END DERIVED -->
