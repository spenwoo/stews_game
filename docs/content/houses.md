# Houses and rentals

Copied from `data_files/Life Data File.xlsx` (Houses sheet). That folder is
user-owned — this file is the working copy. Do not edit the spreadsheet from
here.

Full buy / mortgage / sell / move / foreclosure rules:
[doc 12](../12-karma-health-housing-start.md#3-homeownership).

**Multiplayer: exclusive.** A purchased house leaves the lobby pool until it
is sold or foreclosed. Unchosen cards go back. Ahead players see a better
trio on average. Solo: full deck. Rentals are **not** exclusive — any number
of players may hold the same rental type.

**Perks are hidden until purchased.** The draw shows name and price only.
The perk (title, stat buff, spin bonus, and so on) is revealed after you
own it. Same rule for rentals.

Prices are list prices in the table. Current value is list price plus the
shared housing market (every lobby spin ticks every owned house — table in
[doc 12](../12-karma-health-housing-start.md#appreciation)). Sale price is
always current value. Rentals do not appreciate.

---

## How a housing tile works

There are **four** housing tiles on the board (House I–IV). On each:

| You currently… | The tile offers |
| --- | --- |
| Own no house | Draw **3** remaining houses. Pick one and **pay cash** or **mortgage**, or decline and pick a **rental** |
| Already own a house | **Stay**, **move** the primary, or **buy another** |

**Stay.** Keep what you own. If you own more than one house, you may switch
which is the **primary residence** (that is the only house whose perk is
active).

**Move.** Same as before: draw 3 houses whose list price is **greater** than
the primary's list price. The old primary returns to the pool. Investment
properties you already hold stay.

**Buy another.** Draw 3 remaining houses (any list price). Pay **cash** or
take **another mortgage** (same 20% interest down + full list over 20
paydays). Then choose which owned house is primary. Every house you do
**not** live in is an investment property:

- It still ticks with the shared housing market.
- It does **not** grant its perk (titles, RV +1, stat buffs, etc.).
- Each time **you** spin, it pays **3% of its purchase (list) price** from
  the bank. Other players' spins do not pay you.
- Each mortgage is its own 20-draft, 2-grace loan. Miss both graces on that
  loan and **that** house is foreclosed; other houses you own stay.

Worked example: second house is the Ranch at $260k. Rent is
`$260k × 3% = $7,800` every time you spin. Tune the 3% if that overshoots.

You may also **sell at any time** from the lives sheet (not only on a housing
tile). Sale pays current value, remaining mortgage is paid off from proceeds,
leftover cash is yours, the card returns to the pool. If that was your last
owned house, you must immediately pick a rental. If you still own another,
pick a new primary if you just sold the old one — you do not go back to
renting.

---

## Purchase: cash or mortgage

Both options are always offered for the chosen house.

| Path | What happens |
| --- | --- |
| **Cash** | Pay the full list price from the bank. The house is yours for the rest of the run unless you sell or move. No payday payments, no grace, no foreclosure. Total paid = **100%** of list |
| **Mortgage** | Pay **20% of list price** up front. That 20% is **interest** — it does **not** reduce the balance. The **full list price** is then split into **20 equal amounts**, due automatically from the bank the moment you **cross a payday tile**, until the entire table value is paid down. Total paid = **120%** of list |

Worked example (Ranch house, $260k):

- Cash: pay $260k once.
- Mortgage: $52k down (sunk, not principal). Balance stays **$260k**. $260k ÷ 20 = **$13k** taken on each of the next 20 payday crossings. Lifetime cost **$312k**.

The 20% is why cash is the economic play *if you can fund the whole sticker*. Financing is the liquidity play, and it costs you.

If cash is short of the down payment (or the cash price), that house cannot
be bought that way — pick the other path, a cheaper card, a rental, or take a
bank loan first.

**Estate Minded** (Brains +75 B) doubles appreciation while you own a house.
It does not change list price, down payment, or the 20-payment split.

### Missed payments and foreclosure

Payment is automatic. If the bank cannot cover it:

1. The missed amount stays as **arrears**.
2. You spend **one grace period** (you get **two** total on this mortgage).
3. The next payday tries to collect current payment **plus** arrears.

If a payment comes due with **both grace periods already used** and the bank
still cannot cover it, **foreclosure is automatic**:

- The house returns to the exclusive pool.
- Remaining mortgage is wiped (the bank takes the house). You do not keep
  equity.
- If it was your last house, you must immediately pick a rental. If you
  still own another, choose a primary from what remains.

Grace periods reset if you pay the mortgage off, sell, or take a new mortgage
on a move.

### Selling

Allowed at any time. Price = **current value** (purchase price + appreciation
to date). Mortgage remainder (whatever of the **full list** is still unpaid)
comes out of the proceeds first. The 20% down is already gone — it was never
equity. If that was the last house, you must choose a rental. You may buy
again at a later housing tile. Selling an investment property does not
force you into a rental.

Sell the ranch the day you close, value still $260k, remaining mortgage $260k:
proceeds wipe the loan, leftover **$0**. The $52k down is the interest you
paid to have been in the house at all.

### Moving

Only on a later housing tile, and only to a house with **greater list price**
than the one you have.

| | Rule |
| --- | --- |
| Draw | 3 remaining houses priced above your current list price |
| Move cost | Flat **$10k** from the bank (**Starter Home** waives this) |
| New mortgage | `remaining mortgage + (new list price − old list price)`. Then **reset** that balance across the **next 20 paydays**, payments recalculated. No second 20% interest fee — that fee is only on a financed purchase |
| Cash owners | Remaining mortgage is $0, so the value gap *becomes* the new 20-payment mortgage (face value, no extra 20%). Still pay the $10k |
| Perk | Old primary perk ends. New house perk is revealed on purchase, still hidden at draw. Investment properties keep paying rent, still no perk |
| Old card | The house you moved out of returns to the exclusive pool |

You cannot move *down* in list price on these tiles. To leave a house without
upgrading, sell it (rent only if it was the last one).

---

## Purchase options

Costs in the spreadsheet are thousands of dollars.

| id | name | price | perk (hidden until owned) |
| --- | --- | --- | --- |
| h-houseboat | Houseboat | $60k | Title: "First Mate [Name]". Visible to other players. No stat effects |
| h-container | Container Home | $60k | |
| h-rv | RV | $80k | Title: "Vanlife [Name]". Visible to other players. **+1 to this player's movement** while owned (does not change the shared market tick) |
| h-treehouse | Treehouse | $80k | +1 karma per paycheck while owned |
| h-trailer | Double-wide Trailer | $90k | |
| h-duplex | Suburban Duplex | $100k | |
| h-starter | Starter Home | $100k | Moving costs are waived |
| h-condo | Urban Condo | $120k | |
| h-sf3 | Single Family 3 Bedroom | $130k | |
| h-beach | Beach Hut | $140k | |
| h-loft | Urban Luxury Loft | $140k | Title: "[Name], The Gentrifier". Visible to other players. No stat effects |
| h-cabin | Log Cabin | $150k | +10 flat buff to Brawn |
| h-townhouse | Townhouse | $150k | |
| h-split | Split Level | $160k | |
| h-cottage | Countryside cottage | $180k | |
| h-brownstone | Brownstone | $200k | |
| h-colonial | Colonial | $200k | |
| h-chalet | Alpine Chalet | $225k | Title: "Monsieur [Name]" / "Mademoiselle [Name]". Visible to other players. No stat effects |
| h-farmhouse | Farmhouse | $240k | |
| h-ranch | Ranch house | $260k | |
| h-tudor | Tudor | $275k | |
| h-penthouse | Penthouse | $280k | Title: "[Name], the Playboy" / "[Name], the Playgirl". Visible to other players. No stat effects |
| h-lakehouse | Lakehouse | $300k | |
| h-contemporary | Contemporary Modern | $325k | |
| h-mcmansion | McMansion | $340k | |
| h-villa | Poolside Villa | $360k | |
| h-victorian | Victorian | $375k | Title: "Count [Name]". Visible to other players. No stat effects |
| h-castle | Scottish Castle | $450k | Title: "Lord [Name]". Visible to other players. No stat effects |
| h-mega | Mega Mansion | $600k | Title: "[Name], The Superior". Visible to other players. No stat effects |

29 cards. Draw-3 from this deck is plenty of variety. Titles are public (they
are the point); other perks stay off the HUD until you own the card.

Career discounts that mention "housing related payments" apply to mortgage
paydays, the cash purchase, the $10k move fee, and rental paydays — not to
appreciation.

---

## Rental options

Rent is charged automatically on every payday crossing, same hook as a
mortgage payment. No down payment, no equity, no appreciation, no
foreclosure. You may switch rentals only at a housing tile, after a sale, or
after foreclosure.

Perks (and the Studio child gate) are **hidden until chosen**, except the
Studio rule has to be enforced at pick time so a parent cannot land in it.

| id | name | rent / payday | perk (hidden until chosen) |
| --- | --- | --- | --- |
| r-basement | Parents Basement | $0 | 50-pt debuff to Buds: absolute value of Buds is reduced by 50, floored at 0 |
| r-motel | Motel Room | $10k | +5% chance of rolling a layoff while chosen |
| r-studio | Studio Apartment | $20k | Cannot be selected if the player has any children |
| r-hotel | Hotel Suite | $30k | 20-pt debuff to Brawn: absolute value of Brawn is reduced by 20, floored at 0 |
| r-house | Rental House | $40k | No debuff |

Absolute-value debuff means the stat is pulled **toward zero** (a +60 Buds
in the basement becomes +10; a −60 becomes −10). Floor 0: a +10 or −10
Basement tenant sits at 0 Buds from this effect.

If you are in a Studio and then have a child, you must immediately re-pick a
legal rental (or buy, if a housing tile is resolving).
