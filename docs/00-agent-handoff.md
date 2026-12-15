# 00 — Agent handoff

Read this file before any other doc, and before editing tiles or running tools.
It was written **2026-12-14** from the repo at that date (last design commit
`6cb600c`, 2026-11-26, plus the action-CSV draft that had been sitting
uncommitted since the same day).

**Phase:** design and content only. There is no game client, no engine choice,
no UI implementation, no netcode, and no deploy. Do not start those.

**Repo:** <https://github.com/spenwoo/stews_game> on `main`.
**Player-facing name:** Stew's Game. A reimagined *Game of Life*.

If a design doc and this file disagree, trust this file for *status* and trust
the file named in [What to trust](#what-to-trust) for *rules*. Several docs
still describe an earlier, shorter board.

---

## Status block

```
phase: design
game_code: none
board: branched spine, ~362 squares on the typical (no-school) path, 14 paydays
stats: Brains, Brawn, Buds (−100..+100). Karma is a separate uncapped currency.
perks: 48 authored (2 picks × 4 thresholds × 2 directions × 3 stats)
careers: 47 titles copied from the spreadsheet
houses: 29 + 5 rentals copied
schools: named campuses copied
outcomes: 287 user-authored rows, text filled, encoding cp1252
actions: 101 rows. 69 have text (34 type=user, 35 type=agent). 215 action slots.
next_task: keep writing actions.csv in board order, starting at to_marriage
do_not_run:
  - py tools/seed_tiles.py          # retired; it overwrites both CSVs
  - py tools/gen_board_slots.py     # refuses to run until ACTION_FIELDS is updated
```

Recount after any CSV edit:

```
py -c "import csv,io,collections; from pathlib import Path
def load(p):
    b=Path(p).read_bytes()
    t=None
    for e in ('utf-8-sig','utf-8','cp1252'):
        try: t=b.decode(e); break
        except UnicodeDecodeError: pass
    return list(csv.DictReader(io.StringIO(t)))
a=load('docs/content/tiles/actions.csv'); o=load('docs/content/tiles/outcomes.csv'); s=load('docs/content/tiles/board-slots.csv')
print('actions', len(a), 'with text', sum(1 for r in a if (r.get('good') or '').strip()))
print('outcomes', len(o), 'with text', sum(1 for r in o if (r.get('text') or '').strip()), 'blank region', sum(1 for r in o if not (r.get('region') or '').strip()))
print('slots', collections.Counter(r['type'] for r in s))"
```

---

## Do this next

The active job is **action-tile prose** in `docs/content/tiles/actions.csv`.
Outcome tiles already have a full user pass. Perks, careers, houses, and
schools are already copied out of the spreadsheet.

Write in this order (same order as the bottom of
[content/tiles/board.md](content/tiles/board.md)):

1. Finish the early regions that are still short of their action-slot count:
   `youth` (8 cards / 10 slots), `work` (4/5), `early_career` (4/5).
   `college` (10/9) and `grad` (7/5) already cover one game.
2. **`to_marriage` is where the last session stopped.** Squares 43–78, 17
   action slots. One real card (`fa-a01`, `type=user`) and four empty stub
   rows (`fa-a02`–`fa-a05`). Fill the stubs, then add cards until the region
   has at least 17, preferably ~34.
3. Replace `type=agent` drafts. They are placeholder sentences from the old
   symmetric-X seed. They are not locked voice. Regions: `lone`, `open_lone`,
   `to_house1`, `brawn`, `open_brawn`, `scholar`, `open_scholar`, `social`,
   `open_social`, `to_house4`, `to_retire`.
4. Regions with **zero** action cards, in board order: `to_brawn` (4 slots),
   `to_child1` (15), `to_house2` (6), `to_child2` (7), `to_house3` (6),
   `to_social` (5), `to_child3` (13), `to_midlife` (6).

While doing that:

- Set `type` to `user` on every card a human wrote or that you write as the
  continuation of that voice. Leave `agent` on untouched placeholders.
- Keep `region` as the engine key. Leave `slot_id` blank unless a square must
  always show that exact card.
- Give every new id a prefix that is unique to the region. `sp-` is already
  used by both `to_house4` and `to_retire` and has collided. See
  [Data hazards](#data-hazards).
- Match the voice already in the `type=user` rows: specific, contemporary,
  willing to be messy (a night class, a bad date, a shortcut at work). The
  "voice lock" table in [content/action-tiles.md](content/action-tiles.md)
  still quotes the **old** youth sentences ("Train for a half marathon").
  Those sentences are gone from the CSV. Do not paste them back.
- One sentence per option. Money usually fights the virtuous option: the
  good choice costs cash, the bad choice is free or pays.
- Stop at content. Do not open an engine, framework, or deploy discussion
  in the same change unless the user asks.

After actions are past ~1× coverage, the remaining content jobs are in
[Still open](#still-open). The biggest non-prose holes are blank career
special perks, the mid-life crisis deck (6 starters, target 8–12), and
family-gated cards (`gates=married|parent|no_children`).

---

## What this game is

A phone-first life board. You roll, move along a fixed path from youth to
retirement, collect salary when you land on or pass a payday, and resolve the
square you land on.

Most squares are a **choice between two lives**, not a thing that happens to
you. The stat on each option, and the direction it moves, stay hidden until
after the pick. Consistently "good" choices climb a stat; consistently "bad"
choices sink one. Crossing ±25 / ±50 / ±75 / ±100 offers a perk. You pick one
of two perks at that threshold. The perk is on only while you still hold the
threshold. Falling below turns it off; climbing back does not make you pick
again.

Solo is one sitting of about ten minutes, played for score. Multiplayer is
the same rules for 2–6 players, **asynchronous over days**: a push
notification when it is your turn, no shot clock, a 24-hour auto-play
backstop so abandoned games end. Turns stay in order but are **pipelined**
(a fast player is not stuck behind someone who has already moved this round).

Full pitch: [01-design-overview.md](01-design-overview.md).

---

## Settled rules

Do not re-open these unless a playtest or a direct user instruction breaks
them. "Proposal" in the docs means a starting number. "Settled" means decided.

### Character

- Body, hair, shirt, pants. Cosmetic only. Minimal 3D, third-person camera,
  mobile first. [07-art-and-presentation.md](07-art-and-presentation.md).
- Opening class is a nature, not a point budget: **+15 to one stat and −15
  to another**, or **Ambivalent** (no shift). Seven names: Scholar,
  Pretentious, Jock, Stoic, Charmer, Jolly, Ambivalent.
  [12-karma-health-housing-start.md](12-karma-health-housing-start.md).
- Three stats may grow later (Q5b). Build stats and perks as data, not as
  three hardcoded fields. Candidate fourth/fifth names have not been chosen.
  Authoring 48 perks again is the expensive part, so name any new stat
  before a large perk rewrite.

### Actions and outcomes

- Action: two options. Good raises a stat. Bad lowers a stat (same stat, or
  a split). Hidden until after the pick. Default magnitude **10**. The
  written rule is **same magnitude inside one card**, good always positive,
  bad always negative, so a random pick has expected value 0.
  [03-board-and-tiles.md](03-board-and-tiles.md).
- The working CSV has started to **break that rule**. See
  [Action schema](#action-schema-in-progress). Do not "fix" user rows back
  to ±10 until the user says the experiment is over.
- Outcome: no choice. Money and/or karma. Optional `tags=health` (ignored
  while the perk Roid Rage is active).
- Salary pays on **land or pass**. Action and outcome resolve **on land
  only**. Life-event stops always halt.
- Seasons (summer → fall → winter → spring, retire in spring) are **scenery**.
  They do not pick cards and do not change rules. Cards are drawn by `region`.

### Board

- Long on purpose, so a committed player can max a tree (~30 action
  resolutions at X=10; the current map lands ~51 on a 1–6 spinner).
- Six forks. You walk one side. If you qualify you may choose the gated
  side; if you do not, you take the open side. About three quarters of a
  typical walk is shared spine. Stat-gated forks add no paydays.
- Path, typical (no-school) walk:

  Start → Youth 19 → University.
  College 18 with 0 paydays, **or** No-school 12 with 2 paydays and a job
  drawn at University.
  College only: Grad fork (9-tile spur or skip) → Career stop.
  Both paths meet at Early career 9.
  Spine 36 → Marriage → Buds ≤ −25 fork (16) → Spine 25 → House I →
  Spine 8 → Brawn ≥ +25 fork (16) → Spine 31 → Children I →
  Brains ≥ +75 fork (16) → Spine 13 → House II → Spine 15 → Children II →
  Spine 11 → House III → Spine 9 → Buds ≥ +50 fork (14) →
  Spine 26 → Children III → Spine 12 → Mid-life → Spine 20 → House IV →
  Spine 38 → Retirement.

- Layout source is the table in [content/tiles/board.md](content/tiles/board.md).
  `board-slots.csv` is generated. Edit lengths in the markdown table.
- Ahead vs behind: players in front race the **exclusive** career and house
  pools. Players behind land more action tiles. Neither is strictly better.
  Speedster's spinner face of 7 makes skipping harsher on purpose.

### Life events

Authoritative scripts: [04-life-events.md](04-life-events.md) and
[content/family.md](content/family.md). Stops, in order: University, Career
(college path only), Marriage, House I, Children I, House II, Children II,
House III, Children III, Mid-life, House IV, Retirement. Forks sit between
those as listed above.

- **Education.** No school / undergrad / undergrad+grad map to career tiers
  1 / 2 / 3. Schools and tuitions: [content/schools.md](content/schools.md).
- **Careers.** 47 titles, exclusive in multiplayer (player or spouse).
  Stages Base → Promotion 1 → Promotion 2 after **4** and **8** paydays in
  *this job*. Salary is one of five bands around that stage's mid:
  −20% / −10% / mid / +10% / +20%, rounded to $10k. Re-roll the band on
  promotion. One special perk per career; some cells are still blank.
  Authoritative list: [content/careers.md](content/careers.md).
  The $25k–$70k bands and the 1.5× / 2.2× Senior/Executive multipliers in
  [05-economy-and-investments.md](05-economy-and-investments.md) are the
  **old model**. Do not revive them.
- **Layoff** at payday, chance rises when Brains and Buds are low. On layoff,
  reroll a base-tier job inside your education. How hard that should hurt
  (severance, payday-counter reset) is still Q7.
- **Marriage** is optional. Partner presentation is cosmetic. Wedding **$15k**
  before any doubling. Spouse uses your education tier, you earn **50%** of
  their salary, **all costs double** while together, spouse promotes with
  you, spouse cannot be laid off. Together-at-retirement bonus proposal
  **$80k**. Divorce chance scales with negative Buds (formula in family.md):
  a payday check, plus another roll if you pick the bad option on a
  `married` action. Divorce: lose spouse income, costs un-double, **$20k**
  legal, kids stay, `married` cards stop, retirement bonus lost.
- **Children.** Three stops. Each can still be declined. Birth ~$10k,
  adoption ~$40k and +15 karma, or none. Cap 3 from these events. Upkeep
  ~$4k per child per payday, doubled if married. Optional college-for-kid
  stop. Legacy bonus at retirement scaled by karma and Buds. A `no_children`
  slice exists so declining is a path. Kids survive divorce.
- **Housing.** Four stops (House I–IV). Cash = 100% of list. Mortgage = 20%
  interest down (does not reduce principal) + full list over 20 paydays
  (120% total). Two missed payments of grace, then foreclosure, no equity
  kept. Sell anytime; if it was the last house you go to rent. Later stops:
  buy if you have none, move the primary, or buy another. Primary gets the
  hidden perk. Extra houses rent at **3% of list per your spin**.
  [12-karma-health-housing-start.md](12-karma-health-housing-start.md),
  [content/houses.md](content/houses.md).
- **Investments.** Deposit any time. Withdrawal takes one full turn.
  Shortfall can become a bank loan and a karma hit. Any player's spin ticks
  every invested balance and every owned house (housing uses the calmer
  table). Never tie a return to wall-clock time.
- **Karma.** Uncapped currency, starts at 0, hidden from other players.
  Retirement proposal: **$1,000 per point** (Enlightened triples it). Also
  flavors the mid-life crisis and child legacy. Dollar-per-point is tunable.
  Not a 0–100 stat.
- **Health.** Three ailments, stackable, hidden from others: chronic joint
  pain, cancer, Alzheimer's. Roid Rage clears and blocks them. Rates are
  proposals in doc 12. Alzheimer's infliction rate is still a soft number.

### Multiplayer information

- Lives sheet, openable any time. **Show:** age/position, job, house name,
  married, kids. **Hide:** cash, salary, investments, karma, exact stats.
- Whether perk *names* show is still open (Q9 leftover). Proposal: hide them.
- Other players render on the road only within 10 tiles. That radius is also
  the range for Welcomer, Bully, and Networker. There is no general
  gift / favor system.
- Auto-play takes the least destructive default: first option, decline
  optional events, no investment change.
- Notifications are only "it is your turn." Other players' moves belong in
  the turn recap, or people will mute the app.

### Scoring (do not double-count)

```
Net worth   = cash + investments + (house value − remaining mortgage) − loans
Final score = net worth
            + each currently active positive perk's own retirement effect
            + family bonuses
            + karma × $1,000
            + career prestige
```

Perk text **is** the payout. The old "~30% of net worth per positive tier"
figure is an authoring budget from the balance model, not a second multiplier
stacked on the sheet. Negative perks score nothing at the end; they pay
during the run, and they should be windfalls and gambles rather than a
stipend. Details: [content/perks.md](content/perks.md),
[05-economy-and-investments.md](05-economy-and-investments.md),
[09-balance-model.md](09-balance-model.md).

---

## Board and cards, mechanically

Files:

| File | Role |
| --- | --- |
| [content/tiles/board.md](content/tiles/board.md) | Layout source. Change `tiles` / `paydays` here. |
| [content/tiles/board-slots.csv](content/tiles/board-slots.csv) | Generated squares. Do not hand-edit. |
| [content/tiles/actions.csv](content/tiles/actions.csv) | Action prose. Edit this. |
| [content/tiles/outcomes.csv](content/tiles/outcomes.csv) | Outcome prose. User pass is in. Encoding is **cp1252**. |
| [content/tiles/README.md](content/tiles/README.md) | How a card is drawn. Column table is partly stale (still says `X`). |
| [content/action-tiles.md](content/action-tiles.md) | Voice rules. Example table is stale. |
| [content/outcome-tiles.md](content/outcome-tiles.md) | Outcome voice rules. |

Draw rules:

1. Each action/outcome square has a `region`.
2. A card with `slot_id` equal to that square is pinned there.
3. Otherwise the square draws an unused card with the same `region`.
4. `gates` (`married`, `parent`, `no_children`, `grad`, and `divorced` is
   named in family.md) only draw when that flag is on.
5. Cards never jump regions. Season on a slot is a UI tag.

`at` / `thru` / `stretch` are stamps from the generator so a human can sort
the CSV by board position. Shared stretches use the no-school path, which is
why `college` and `work` both start at square 22, and why `early_career`'s
`at` (34) overlaps the college span. **`region` is the key. `at` is a label.**
One college row (`co-a10`) has `at=34` instead of the region span 22–39.
Leave hand-edited `at` values alone until a generator that understands the
new columns can restamp them.

Slot counts from `board-slots.csv` (453 rows): **215 action, 206 outcome,
14 payday, 12 stop, 6 fork.**

### Action fill vs slots

"Filled" means `good` or `bad` is non-empty. `user` / `agent` is the `type`
column. Empty stubs are rows with a region and an id but no sentences.

| region | action slots | filled | of which user | notes |
| --- | ---: | ---: | ---: | --- |
| youth | 10 | 8 | 8 | short 2 for 1× |
| work | 5 | 4 | 4 | short 1 |
| college | 9 | 10 | 10 | covers 1× |
| grad | 5 | 7 | 7 | covers 1× |
| early_career | 5 | 4 | 4 | short 1 |
| to_marriage | 17 | 1 | 1 | **stopped here.** 4 empty stubs |
| lone | 8 | 4 | 0 | agent draft |
| open_lone | 8 | 4 | 0 | agent draft + empty stubs, duplicate ids |
| to_house1 | 12 | 1 | 0 | agent draft |
| to_brawn | 4 | 0 | 0 | unstarted |
| brawn | 8 | 4 | 0 | agent draft + stubs |
| open_brawn | 8 | 4 | 0 | agent draft + stubs, duplicate ids |
| to_child1 | 15 | 0 | 0 | unstarted, large |
| scholar | 8 | 4 | 0 | agent draft + stubs |
| open_scholar | 8 | 4 | 0 | agent draft + stubs, duplicate ids |
| to_house2 | 6 | 0 | 0 | unstarted |
| to_child2 | 7 | 0 | 0 | unstarted |
| to_house3 | 6 | 0 | 0 | unstarted |
| to_social | 5 | 0 | 0 | unstarted |
| social | 7 | 4 | 0 | agent draft |
| open_social | 7 | 4 | 0 | agent draft + stubs |
| to_child3 | 13 | 0 | 0 | unstarted, large |
| to_midlife | 6 | 0 | 0 | unstarted |
| to_house4 | 10 | 1 | 0 | agent draft; **id prefix collides with to_retire** |
| to_retire | 18 | 1 | 0 | agent draft; same collision |

2× coverage (so two games don't repeat the strip) is unmet everywhere that
matters. Spine strips are the bulk of the remaining writing.

### Outcome fill

287 data rows, all `author=user`, all have `text`. Every region that has
outcome slots has at least as many cards as slots (several have extra).
Five rows have **no region**: `sp-o18` through `sp-o22`. Their text is
market-shock flavor (crop prices, a sentiment swing, a trading-algorithm
spike, a credit cycle). The investment rules say one-off market shocks are
"later." Do not assign them a `region` just to make the blank go away; ask,
or leave them until shocks are designed. They will not draw while `region`
is empty.

Authored outcome amounts do **not** stick to the voice-doc ladder
($0 / ±$2k / ±$5k / ±$10k / ±$25k / ±$40k). The file contains many $1k and
$3k swings, and 123 rows with money left blank. Treat the CSV as the
content. Do not round it onto the ladder unless asked.

`outcomes.csv` is Windows-1252 (curly apostrophes). Read it with a cp1252
fallback. Writing it back as UTF-8 is fine if every character survives.
Do not open-and-save it in a tool that mangles the apostrophes.

---

## Action schema in progress

Committed history (through `6cb600c`) used one column, `X`, magnitude only.
The good option was +X and the bad option was −X.

The working file, included in the same commit as this handoff, changed the
header to:

```
at,thru,stretch,id,region,slot_id,pair,good_stat,bad_stat,good_stat_x,bad_stat_x,good,bad,good_money,bad_money,gates,notes,type
```

| New column | Observed meaning |
| --- | --- |
| `good_stat_x` | Signed amount applied to `good_stat` if the player picks good. User rows use +10 or +15. |
| `bad_stat_x` | Intended as the signed amount on `bad_stat` if they pick bad. User rows usually use −5, −10, or −15. |
| `type` | `user` (Spencer's prose) or `agent` (placeholder). Empty on stub rows. |

`tools/gen_board_slots.py` still lists `X` in `ACTION_FIELDS` and writes with
`extrasaction="ignore"`. A rewrite would delete `good_stat_x`, `bad_stat_x`,
and `type`. The script now **exits before writing anything** if those extra
columns are present. Update `ACTION_FIELDS` (and the column docs) only after
the user confirms the new shape. Until then, stamp `at` / `thru` / `stretch`
by hand or leave them.

### The sign convention is not clean

On `type=user` cards, 22 filled rows are a matched pair (good positive, bad
the negation). 12 are not. Examples of the mismatch:

- Unequal magnitudes, signs still opposed: `su-a03` +10/−15, `su-a06` +10/−5,
  `co-a05` +10/−15, `co-a06` +15/−5, `ct-a01` +15/−10, `gr-a03` +10/−5.
- `bad_stat_x` is 0: `co-a04` (sleeping in moves nothing).
- `bad_stat_x` is **positive**, which would raise a stat on the "bad" option
  if the column is a signed delta: `su-a04`, `wk-a04`, `co-a02`, `gr-a02`
  (all +10/+10) and `gr-a05` (+10/+5).

Two readings are possible. (1) The user is writing signed deltas and some
bad options were left positive by mistake. (2) Both columns are magnitudes
and the minus sign was only added when the user thought about it. The docs
still say reading (2) plus "same magnitude." The CSV mostly looks like
reading (1).

**Do not normalize these cells.** Continue new `user` cards in the pattern
the user used most often: `good_stat_x` positive, `bad_stat_x` negative,
magnitudes near 10, unequal when the choice is lopsided. Flag the positive
`bad_stat_x` rows to the user instead of silently flipping them.

`type=agent` rows still have the old single 10 sitting in `good_stat_x` and
a blank `bad_stat_x`, because a column was inserted under them. If you
rewrite an agent row into user voice, set both numbers.

Other authoring drift already in user rows, also leave it unless asked:

- Money off the ladder ($100, $50, $4,000, $8,000, $15,000).
- `co-a06` notes "Changes depending on player gender." There is no column
  for that yet. Do not invent a gender-variant system in passing.
- A few bad options are much harsher than "lazy" (crime, exploitation).
  That is the current voice of the college/grad stretch. Matching it is
  fine; sanding it back to the old wholesome examples is a rewrite the user
  did not ask for.

---

## Data hazards

Fix these when you next touch the rows. Do not do it as a drive-by that also
rewrites prose.

**Duplicate action ids** (must be globally unique):

| id | why |
| --- | --- |
| `ol-a03`, `ol-a04` | one empty stub and one filled card, same id, both `open_lone` |
| `ob-a02`, `ob-a03` | same pattern, `open_brawn` |
| `oh-a02`, `oh-a03` | same pattern, `open_scholar` |
| `sp-a01` … `sp-a06` | used in **both** `to_house4` and `to_retire` |

The `sp-` collision is a prefix bug, not just a blank row. Give `to_house4`
and `to_retire` different prefixes (the outcome file already uses `h4-o` and
`rt-o`).

**Blank-region outcomes:** `sp-o18`–`sp-o22`. See above.

**Retired seeder:** `tools/seed_tiles.py` still contains the October card
list (old youth copy, `season`/`branch` columns, region id `career_track`).
`main()` now exits without writing. Do not "re-enable" it to regenerate
anything.

**Spreadsheet vs markdown.** `data_files/Life Data File.xlsx` is user-owned.
Do not edit it from an agent session. Derived copies live in `docs/content/`.
The xlsx was last written **2026-11-08**. `perks.md`, `careers.md`, and
`schools.md` were copied that day. `houses.md` was edited again on
**2026-11-12** when the extra-house rules landed, so housing *rules* in doc
12 and houses.md win over a raw cell if they differ. If the xlsx is newer
than those markdown files the next time you look, re-diff before trusting
the copy.

---

## What to trust

| Question | Trust | Ignore or treat as old |
| --- | --- | --- |
| Where to resume | this file | the "where you left off" section of [11-pickup-checklist.md](11-pickup-checklist.md) |
| Board shape, region ids, slot counts | [content/tiles/board.md](content/tiles/board.md), `board-slots.csv` | any "72 tiles" or "12 paydays" figure |
| Action sentences and numbers | `actions.csv` | the voice-lock table in action-tiles.md; `tools/seed_tiles.py` |
| Outcome sentences | `outcomes.csv` | outcome-tiles.md examples; the money ladder as a law |
| Perk names and effects | [content/perks.md](content/perks.md) | doc 02's "24 perks" sentence (that count forgot the two-pick rule; it is **48**) |
| Career pay | [content/careers.md](content/careers.md) | doc 05 "Salary bands" and the 1.5× / 2.2× paragraph. Doc 04's promotion table matches careers.md |
| Houses, mortgage, extra homes | doc 12 and [content/houses.md](content/houses.md) | |
| Marriage, kids, divorce formula | [content/family.md](content/family.md), doc 04 | |
| Karma, ailments, opening class, youth-before-college | doc 12 | midlife-crises.md's line that says Q1 is still open. Q1's *shape* is settled; crisis thresholds are not |
| What is undecided | [Still open](#still-open) and [08-open-questions.md](08-open-questions.md) | doc 08's resolved table is useful; its blocking labels are partly historical |
| Balance numbers | doc 09 findings **3–7**, and only as shape | findings 1–2 (short board, asymmetric tiles). The model has not been rebuilt for 362 squares or for sheet perks |
| Async duration | the *method* in [tools/async_pacing.py](../tools/async_pacing.py) | the quoted 24.7 vs 8.5 days. Those were computed for the short board. Re-run before citing a calendar length |
| Scoring | the formula in this file and the bottom of doc 05 | stacking a 30% multiplier on top of perk text |

Doc 01's comparison table still says "five stats" and "Senior/Executive."
The body of the design is three stats and Promotion 1 / Promotion 2.

Doc 06's pacing section still walks through a 72-tile solo game. The mode
decision (async, pipelined, 24h backstop, lives-sheet visibility) is settled.
The turn-count arithmetic is not.

Doc 10 still says action and outcome tiles are examples. Outcomes are a full
pass. Actions are the live job.

---

## Still open

Blocking or content-shaping, in the order they actually matter now:

1. **Confirm or abandon the two-column stat deltas.** Until then, write new
   user cards with signed `good_stat_x` / `bad_stat_x` and do not mass-edit
   the 12 mismatched rows. Update `ACTION_FIELDS`, action-tiles.md, and
   tiles/README.md in the same change if the user locks the new columns.
2. **Q2 — uncommitted play.** A player who mixes good and bad stays near zero
   stats and, in the old model, finishes ~39% behind either committed build.
   Accept that, flatten it, or add a mid-tier reward. Feel decision.
3. **Q4 leftover — spinner.** Long board + land-only is the working answer,
   so stop-spaces and pass-and-resolve are out. 1–6 vs 1–3 vs physical dice
   is still a feel choice. Shared investment/housing ticks are always a fair
   1–6 even if a player's own movement die differs.
4. **Q4b — pipelined turns.** Proposed and documented. Still worth a human
   "yes, this feels like taking turns."
5. **Q5b — fourth or fifth stat.** Cheap to name now, expensive after another
   perk pass. No candidates written down.
6. **Q6 leftover — career special perks.** Fill the blank cells in
   careers.md. Confirm five salary bands against the spreadsheet note that
   also says "±1 extra level."
7. **Q7 — layoff pain.** Severance, keep education tier on the reroll,
   payday counter resets to 2 instead of 0, Executive immune. Softening
   layoffs buffs negative builds, because they sit near the high layoff rate.
8. **Q9 leftover — perk names on the lives sheet.** Proposal: hide them.
9. **Karma $/point** (proposal $1,000) and **Alzheimer's rate** (proposal 2%
   per spin after 25% of the board).
10. **Mid-life crisis resolution.** Blind draw vs pick 3. Six starter cards
    in [content/midlife-crises.md](content/midlife-crises.md); target 8–12.
    Thresholds that map a karma total onto "low" vs "high" are not set.
11. **Family-gated card quotas** in family.md: `married` ~12 actions + 6
    outcomes, `parent` ~16+8, `no_children` ~8+4, `divorced` ~4+2. Mostly
    unwritten. Fold them into the region pools (`gates` column), do not make
    a second list.
12. **Life-event UI copy** (university, marriage, house picker, children,
    college-for-kid, retirement screen). After the lists, not before.
13. **End condition.** Proposal: everyone finishes, not first-to-retire.
14. **Smaller product questions** in doc 08: board-overview camera, how far
    ahead tiles are readable, lobby invite, join-after-start (almost
    certainly no), quit vs auto-play, several games at once (probably yes),
    nudge, recap as 3D replay vs cards, partial investment withdrawal
    (proposal: yes), deposit instant / withdraw delayed (proposal: yes).

Explicitly settled, so they are not on this list: three stats, karma as
currency, symmetric-intent action tiles, long branched board, region-based
card draw, cosmetic seasons, education fork including the college-only grad
spur, marriage doubling, Buds-scaled divorce, children upkeep, four housing
stops with extra homes at 3% rent, shared-spin investments, exclusive
careers and houses, net-tier thinking without a hidden 30% multiplier,
opening classes, pipelined async with a 24h backstop, lives-sheet visibility,
Welcomer / Bully / Networker as the only proximity rules.

---

## History

The repo started as an empty GitHub project. Design work began **2026-10-29**
and stayed in markdown, CSV, and two small Python models. No engine was
chosen on purpose: the user asked to plan and balance first, and to build
the client only after the rules were stable.

| When | Commit | What changed |
| --- | --- | --- |
| 2026-10-29 | `df389d1` | Design docs 01–11, content lists, pickup checklist, balance model. User decisions already in that pass: three stats (down from an earlier five), karma separate, async multi-day play with notifications and no shot clock, a long board so perk tiers are reachable, action tiles as hidden ±X with EV 0, marriage optional with doubled costs, divorce chance tied to negative Buds, children as upkeep plus a real path rather than a trophy. |
| 2026-10-29 | `30c2a5f` | Ignore Python cache. |
| 2026-11-08 | `c9f7647` … `e011cf9` | `data_files/Life Data File.xlsx` uploaded (perks, careers, houses, schools). |
| 2026-11-08 | `a94fca0` | Doc 12 locks karma, the three ailments, mortgage math, youth-before-college, and opening classes. Board becomes a region-pool map. Tile slot CSVs start. Extra house and children stops are in. Early Buds fork is in. |
| 2026-11-19 | `0fe2682` | College-only grad spur. No-school joins at early career and never sees the Career stop. Outcome CSV gains an `author` column; empty slots get temporary fills. |
| 2026-11-20 | `80947fa` | `at` / `thru` / `stretch` stamped onto both CSVs from the layout. |
| 2026-11-26 | `6cb600c` | Temporary outcomes replaced. 287 user-authored outcome rows. |
| 2026-11-26 (uncommitted until the handoff commit) | working tree | User rewrote early action cards and changed the action header to `good_stat_x`, `bad_stat_x`, and `type`. Later regions left as agent drafts plus empty stubs. Duplicate ids introduced. |
| 2026-12-14 | this file | Handoff. `seed_tiles.py` retired. `gen_board_slots.py` refuses to run while it would drop the new action columns. |

The balance model (`tools/balance_model.py`, doc 09) earned its keep on the
first day: the original short board could not reach ±100, and an asymmetric
"raise one stat, lower another by less" rule made the negative path unable
to go deep. Both were fixed by design (long board, symmetric ±X) before the
spreadsheet existed. The model was **not** re-run against sheet perks or the
362-square map. Quote findings 3–7 for the shape of scoring, marriage,
children, and education. Rebuild the model before treating any dollar figure
from it as current.

---

## Repo map

```
README.md                          entry point; points here
docs/00-agent-handoff.md           this file
docs/01-design-overview.md         pitch and pillars
docs/02-character-and-stats.md     creation, stats, perk thresholds
docs/03-board-and-tiles.md         tile types, movement, ahead/behind
docs/04-life-events.md             university through retirement
docs/05-economy-and-investments.md money, investments, loans, scoring
docs/06-modes-and-multiplayer.md   solo vs async, HUD, pipeline, timeout
docs/07-art-and-presentation.md    3D direction, camera, mobile
docs/08-open-questions.md          undecided items and a resolved table
docs/09-balance-model.md           Monte Carlo notes (partly superseded)
docs/10-content-inventory.md       authoring targets (status line is stale)
docs/11-pickup-checklist.md        older checklist; banner points here
docs/12-karma-health-housing-start.md
docs/content/                      perks, careers, houses, schools, family, crises
docs/content/tiles/                board + the two card CSVs
data_files/Life Data File.xlsx     user-owned source sheet; do not edit
tools/balance_model.py             re-run when economy numbers change
tools/async_pacing.py              re-run when turn count or latency assumptions change
tools/check_links.py               internal markdown links
tools/gen_board_slots.py           layout → slots. Currently refuses (see above)
tools/seed_tiles.py                retired
```

Link check, when docs change:

```
py tools/check_links.py
```

Models, when a **number** changes (not when a sentence changes):

```
py tools/balance_model.py --runs 20000
py tools/async_pacing.py
```

Both models still assume the old short board. Read the source before
believing a printed day-count or a perk-parity percent.

---

## Out of scope until the user says otherwise

- Engine / framework / language for the client
- Game code, UI implementation, art pipeline, account system, push
  notifications, netcode
- Web deploy
- Rewriting settled rules "for consistency"
- Editing `data_files/`
- Regenerating CSVs from `seed_tiles.py`
- Running `gen_board_slots.py` before `ACTION_FIELDS` includes
  `good_stat_x`, `bad_stat_x`, and `type`

The user has been explicit since the first session: pin the rules and the
lists, then build.
