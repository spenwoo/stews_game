# Outcome tiles

**List:** [tiles/outcomes.csv](tiles/outcomes.csv). **Map:** [tiles/board.md](tiles/board.md).
This page is the voice rules. New cards go in the CSV, tagged with a
`region` from the board layout — not a season.

No choice. Land, read, apply, continue. These are the luck and the pacing
relief between decisions.

| Column | Meaning |
| --- | --- |
| author | `user` = you wrote it. `agent` = temporary stand-in to replace |
| at | First board square of this stretch (1 = Start). Sort by this. |
| thru | Last board square of this stretch |
| stretch | Readable name (`Youth`, `Spine to House I`, …) |
| id | Stable handle |
| region | `region_id` from [board.md](tiles/board.md) — engine key |
| slot_id | blank (shuffle in region) or a pinned square |
| money | Cash change |
| karma | Karma change |
| text | Player-facing one-liner |
| gates | blank or `married` / `parent` / `no_children` / `grad` |
| tags | optional: `health` (ignored while **Roid Rage** is active) |
| notes | Design intent |

`at` / `thru` / `stretch` are generated. Sort by `at` when writing: a card
at 148–178 is mid-game (kids / House I neighborhood), not youth. The
card still shuffles anywhere in that stretch unless you pin `slot_id`.

Use the money ladder: $0 / ±$2k / ±$5k / ±$10k / ±$25k / ±$40k. Karma in
small integers until Q1 locks a range — examples use ±3 to ±8.

Write the card for the life stage of its `at`–`thru` stretch. Mix roughly half
money-up, half money-down, with karma riding on about a third of them.
Target: at least as many outcome cards as outcome slots in that region;
2× so games don't repeat.

---

## Voice lock (youth examples)

These are already in the CSV. They lock tone — don't duplicate them.

| id | money | karma | text | notes |
| --- | --- | --- | --- | --- |
| su-o01 | +2000 | 0 | Tax refund. You forgot you were owed this. | |
| su-o02 | -2000 | 0 | Parking tickets you ignored caught up. | |
| su-o03 | +5000 | 0 | Your old couch sold for more than it deserved. | |
| su-o04 | 0 | +5 | You returned a wallet. They wrote you a note. | Pure karma |
| su-o05 | -5000 | 0 | The used car needs a new transmission. Already. | |
| su-o06 | +2000 | +3 | A friend covers dinner. You were going to. | |
| su-o07 | -2000 | -3 | You "forget" to split the bill evenly. | |
| su-o08 | 0 | -5 | You ghost a group project and it shows. | |
