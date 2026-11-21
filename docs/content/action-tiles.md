# Action tiles

**List:** [tiles/actions.csv](tiles/actions.csv). **Map:** [tiles/board.md](tiles/board.md).
This page is the voice rules. New cards go in the CSV, tagged with a
`region` from the board layout — not a season.

**Format.** Player sees `good` and `bad`. After they pick, reveal `stat`
and `±X`. Money applies immediately if present.

| Column | Meaning |
| --- | --- |
| at | First board square of this stretch (1 = Start). Sort by this. |
| thru | Last board square of this stretch |
| stretch | Readable name (`Youth`, `Spine to House I`, …) |
| id | Stable handle, never reuse |
| region | `region_id` from [board.md](tiles/board.md) — engine key |
| slot_id | blank (shuffle in region) or a pinned square |
| pair | `same` (both options hit one stat) or `split` (good hits A, bad hits B) |
| good_stat | Stat the good option raises |
| bad_stat | Stat the bad option lowers |
| X | Magnitude, default 10 |
| good | Player-facing virtuous / effortful option |
| bad | Player-facing lazy / selfish / short-sighted option |
| good_money | Cash change if they pick good (negative = cost) |
| bad_money | Cash change if they pick bad |
| gates | blank, `married`, `parent`, `no_children`, `grad` |
| notes | Design intent, not player-facing |

Hidden from the player until after the choice: both stats, both signs, both
amounts. They can infer from flavor over time. Do not invert good/bad.

Write the card for the life stage of its `at`–`thru` stretch. Youth sounds
like first jobs and roommates; `to_retire` (late 300s) sounds like letting
go. `at` / `thru` / `stretch` are generated — sort by `at` when writing.
Seasons are scenery on the board, not a deck you author against.

Target: at least as many action cards as action slots in that region; 2×
so games don't repeat. Spine strips (`to_marriage`, `to_house1`, …) are
the bulk of the work.

---

## Voice lock (youth examples)

These are already in the CSV. They lock tone — don't duplicate them.

| id | pair | good_stat | bad_stat | X | good | bad | good_$ | bad_$ | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| su-a01 | same | brawn | brawn | 10 | Train for a half marathon | Snack time on the couch | -100 | 0 | Canonical example |
| su-a02 | same | brains | brains | 10 | Take the night class | Binge the whole series | -2000 | 0 | Good costs money |
| su-a03 | same | buds | buds | 10 | Show up to your roommate's birthday | Ghost the group chat | -50 | 0 | Tiny cost, social |
| su-a04 | split | brains | buds | 10 | Stay in and finish the certification | Go out, you'll study tomorrow | 0 | -40 | Split: future vs. tonight |
| su-a05 | split | buds | brawn | 10 | Help a friend move | Sleep in, they have other friends | 0 | 0 | |
| su-a06 | same | brawn | brawn | 10 | Bike to work all month | Lease the flashy compact | 0 | -8000 | Bad *costs* — short-sighted spend |
| su-a07 | split | brains | brawn | 10 | Cook actual dinners | Takeout every night | -200 | -1500 | Both cost; bad costs more |
| su-a08 | same | buds | buds | 10 | Call your parents on Sunday | Let it go to voicemail again | 0 | 0 | |
