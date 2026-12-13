# Week 14

**Opponent:** Pipefitters 309 (team 7) · **Result:** — · **Final score:** —

Team: Team Auto Pick (3–10, out of the playoff race; week 14 is the last
regular-season week) · Source: `yahoo_web.py sync 14` (web session), fetched
2026-12-13T02:30Z (Sat Dec 12, 8:30 pm CST). Analysis run Sat Dec 12
~8:30–9:30 pm CST. Game times are Yahoo's (Central).

Analysis by: **Opus 5.5** (`claude-opus-5-5`), via `/start-sit`.

## Before

### Zero check

`lineup_check.py`: **no starter is Out, on bye or locked at 0. One starter is D,
and the lineup as it stands has two dead RB slots.**

* **RB: Ollie Gordon II, D (ankle), DNP all week, locks Sun 12:00 pm.** Fix:
  Taylor and Harvey to RB, Gordon to the bench (#1).
* **RB: Devin Singletary**, healthy but projected **2** (Y) / **2.2** (S).
  Skattebo is back (limited practice, no designation). Same fix (#1).
* **Jonathan Taylor (Y 17 / S 17.6) is on the bench** after the IND bye. Same fix.
* Earliest lock among my players: **Sun 12:00 pm.** Nothing locked yet
  (MIN @ NE Thursday had none of mine).

### Roster changes since the last log

* Week 13's four transactions were all made. Fannin cleared and was swapped
  back to TE.
* Harvey activated from IR-R (Dec 5). Dike moved from O to **IR**. Cooper back
  (full practice, no designation). Gordon D (ankle).
* No moves since week 13.

### Recommended lineup

| Slot | Player | Yahoo | Sleeper | Game (Central) | Change |
|---|---|---|---|---|---|
| QB | Joe Milton (add) | 18 | 17.6 | IND @ PHI, Sun 12:00 pm | **IN** for McCarthy, #2 |
| WR | Chris Olave | 14 | 13.3 | NO @ CAR, Sun 12:00 pm | — |
| WR | Stefon Diggs | 12 | 12.0 | HOU @ WAS, Sun 12:00 pm | — (DNP, no designation, #5) |
| WR | Emeka Egbuka | 10 | 10.4 | TB @ BAL, Sun 12:00 pm | — |
| RB | Jonathan Taylor | 17 | 17.6 | IND @ PHI, Sun 12:00 pm | **IN** from bench, #1 |
| RB | RJ Harvey | 8 | 8.7 | DEN @ NYJ, Sun 12:00 pm | **IN** for Gordon (D), #1 |
| TE | Harold Fannin Jr. | 10 | 10.1 | ATL @ CLE, Sun 12:00 pm | — |
| W/R/T | Khalil Shakir | 9 | 9.1 | BUF @ GB, Sun 7:20 pm | — (#4) |
| K | Chase McLaughlin | 8 | 8.1 | TB @ BAL, Sun 12:00 pm | — (rule 9) |
| DEF | Jaguars (add) | 7 | 7.3 | PIT @ JAX, Mon 7:15 pm | **IN** for Bengals, #3 |

**Projected total:** Yahoo 113 / Sleeper 114. Opponent: Yahoo 120 / Sleeper
128 (McCaffrey 19, Darnold 17, Higgins 15). **Underdog by 7–14, about 10.**
Rule 7 applies at the margin: coin flips break toward ceiling (#2, #4).
The lineup as it stood (Yahoo 82) was a 38-point underdog.

### Bench

| Player | Pos | Yahoo | Sleeper | Game | Status |
|---|---|---|---|---|---|
| Ollie Gordon II | RB | 0 | — | CHI @ MIA, Sun 12:00 pm | **D**, ankle, DNP all week |
| Devin Singletary | RB | 2 | 2.2 | NYG @ SEA, Sun 3:25 pm | Skattebo back |
| Omar Cooper Jr. | WR | 9 | 9.3 | DEN @ NYJ, Sun 12:00 pm | Full practice. Diggs fallback (#5) |
| Dalton Schultz | TE | 6 | 7.7 | HOU @ WAS, Sun 12:00 pm | |
| Xavier Worthy | WR | 5 | 6.7 | KC @ CIN, Sun 12:00 pm | |
| Chimere Dike | WR | 0 | — | TEN @ DET | **IR** |

(McCarthy and the Bengals dropped, see Transactions.)

### Recommendations made

| # | Recommendation | Reasoning at the time | Confidence | Followed? |
|---|---|---|---|---|
| 1 | **RB: Taylor and Harvey start. Gordon and Singletary to the bench** | Zero check. Taylor Y 17 / S 17.6 (4 targets, 21 carries in week 12, before the bye). Gordon is D with an ankle injury (DNP Wed–Fri) and MIA is implied at 11.5 as a 16.5-point dog. Rule 2: fallback chosen as if he is out, and **he stays benched even if active**: no projection, collapsed volume in week 13 (2 targets, 7 carries). Harvey S 8.7 (5 targets, 4 carries in his week 13 return, 16 points) vs free agents Raheim Sanders 9.1 / 6, Estime 9.0 / 7, Braelon Allen 8.5 / 8: noise, and Harvey's role is observed. Singletary at 2.2 is out of the pool. | High | Yes |
| 2 | **QB: add Joe Milton (FA, immediate), drop McCarthy** | McCarthy Y 12 / S 12.0. NYG is implied at **15.0** at SEA, a 9.5-point dog. Both sources put him 5–8 below every streaming option, so this is a projection edge, not a tiebreak. His last four (19, 16, 15, 18) are steady, and the new rule 3 check (compare last four before dropping) puts him level with the field on form. The matchup is the gap. **Immediate adds inside the noise line:** Geno 17 / 19.9 (last four 7, 6, 25, 16; avg 13.5), Milton 18 / 17.6 (13, 6, 37, 14; avg 17.5), Nix 17 / 17.8 (avg 16.0), Herbert 18 / 17.2 (avg 14.8), Mayfield 16 / 16.6 (8, 23, 17, 21; avg 17.2; the most volume, 27–46 attempts). Mendoza 19 / 20.6 is on waivers (W Dec 13), a claim, so he is out (rule 3, certainty). **New tiebreak (recent production, rule 3, ungraded):** Milton 17.5 ≈ Mayfield 17.2, then projection (Milton +1.5) and ceiling (rule 7; 37 in week 12, 3–5 rushes a game). PHI implied 22.8 at home, wind 9. Hurts is on IR and Milton is depth 1 with full practice (Sleeper, nflverse). **Coin flip vs Mayfield and Geno.** | Moderate on the swap, low on Milton over Mayfield/Geno | Yes |
| 3 | **DEF: add the Jaguars (FA), drop the Bengals** | Rule 8. Bengals vs KC at **25.5** (Mahomes), S 5.1. Free-agent DEFs by opponent implied total: **Jaguars vs PIT 15.5** (Rudolph; JAX −6.5 at home; rain 76%; Monday night), **Browns vs ATL 16.8** (Dalton; CLE −3 at home; gusts 22, rain 57%), Eagles vs IND 19.8, Panthers vs NO 20.0. Bears (MIA 11.5) and Seahawks (NYG 15.0) are rostered. Jaguars first on the primary sort, both projections ~7.3. **Target met** (15.5 ≤ 18). Browns are the coin flip behind. **The Bengals must be dropped before their noon lock.** | Moderate (coin flip vs Browns) | Yes |
| 4 | **Flex: Shakir holds** | Pool (rule 4), every flex-eligible player not starting: Shakir S 9.1 / Y 9 (7, 6, 9 targets the last three), Cooper 9.3 / 9 (no game since week 9, 11 targets then; role on return unobserved), Schultz 7.7 / 6, Worthy 6.7 / 5, Gordon (D), Singletary 2.2. Free agents: Tre Tucker 10.1 / 10 (2 targets week 12), Josh Cameron 9.3 / 9 (Mon). All inside noise. Default no change; rule 7 agrees: BUF @ GB is the highest total on the slate (50.5, BUF 26.5). Coin flip. | Low | Yes |
| 5 | **WR: no change. Diggs starts; if WAS lists him inactive (~10:30 am Sun), Cooper to WR** | Olave 14 / 13.3 (15, 11, 7 targets; the week 13 1-pointer was on xFP 13.4), Diggs 12 / 12.0 (6, 7, 5), Egbuka 10 / 10.4 (5, 9, 7). Diggs shows a DNP in the nflverse report with **no game designation**, the same pattern as his rest and personal days in weeks 12–13 (he played both). No web search run; the call does not change unless he is ruled out. Rule 2 fallback is Cooper (NYJ, noon, same kickoff, 9.3). | High | Yes (pending inactives) |
| 6 | **TE and K: no change** | Fannin 10 / 10.1 (7 and 9 targets; full practice) vs Strange (FA, Mon) 9 / 9.6: noise. McLaughlin 8 / 8.1 vs Gay 9 / 9.5 (LV indoor), Shrader 8 / 9.4: rule 9, no bye or weather case (TB @ BAL wind 9). | High | Yes |

### Transactions

| Add | Drop | Reasoning |
|---|---|---|
| Joe Milton (QB, PHI, FA, immediate) | J.J. McCarthy (QB) | #2. Before Sun 12:00 pm |
| Jaguars DEF (FA, immediate) | Bengals DEF | #3. **Before Sun 12:00 pm**: the Bengals lock at noon and cannot be dropped after |

Kept: Gordon, Singletary, Dike (IR), Schultz, Worthy. The season ends after
this week for us, so none of them costs anything, and no further add clears the
bar. Optional: drop Singletary or Dike for Mayfield as a free QB hedge only if
Milton is ruled out before noon (no sign of that).

Both transactions and the lineup made Sat Dec 12. Re-sync at
2026-12-13T02:41Z: lineup matches the table above, `lineup_check.py` reports
no starter out, on bye or locked at 0. Yahoo projects 113 vs 120.

### Lock timing

* **Sun ~10:30 am:** noon inactives. Check Diggs (#5) and Milton.
* **Sun 12:00 pm:** Milton, Olave, Diggs, Egbuka, Taylor, Harvey, Fannin,
  McLaughlin lock. The QB add and the **Bengals drop** must be done by then.
* Sun 7:20 pm: Shakir. Mon 7:15 pm: Jaguars.
* Opponent: Henry, Coleman, Concepcion, Bryant, Higgins, Stevens, Bucs (noon);
  Darnold, Kittle, McCaffrey (3:25 pm).

### What this was decided on

* **Roster/opponent/free agents:** `yahoo_web.py sync 14`, fetched
  2026-12-13T02:30Z, `meta.week` = 14 ✓, free agents in the `S_PW_14` view (267).
* **Injuries:** Yahoo sync status, Sleeper `injury_status`, nflverse week 14
  (329 rows, practice statuses), refreshed 2026-12-13T02:3xZ. Inactives come
  ~10:30 am Sunday; Diggs and Gordon are the ones that matter.
* **Projections and usage:** Sleeper week 14 league-scored (463 players; 260 of
  283 Yahoo records mapped, all rostered non-injured starters included).
  Yahoo weekly projections. ffopportunity weeks 11–13. QB recent production
  from Sleeper weekly stats (weeks 7–13), league-scored.
* **Lines/weather:** ESPN (DraftKings) and Open-Meteo, refreshed 02:3xZ,
  forecasts ~1 day out.
* **Not used, and why:** FantasyPros (no key). QBERT (parser broken). No web
  search: no call hinged on news beyond the injury reports.
* **Prior week graded?** Yes, in this session: week 13 won 95–65. The QB pick
  missed again (Ward 30 vs McCarthy 17), which retired the matchup-based QB
  tiebreaks and added the recent-production one used in #2.
* **DEF target (LESSONS rule 8 tracking):** met. Jaguars face PIT at 15.5.
* **Research cached:** none this week (no web search).

### Open questions / known unknowns

* Diggs's DNP with no designation (expected to be rest).
* Cooper's role on his return.
* Milton over Mayfield and Geno is a coin flip on an ungraded tiebreak.

## After

Filled <date> from <source>. (`/week-review`)

### Actual results

| Slot | Player | Proj (Yahoo / Sleeper) | Actual | Δ |
|---|---|---|---|---|
| | | | | |

**Actual total:** — vs projected —. Opponent: — vs projected —.

### Counterfactual

| Started | Pts | Alternative | Pts | Verdict |
|---|---|---|---|---|
| Taylor, Harvey at RB | | Gordon / Singletary / Estime | | |
| Milton | | McCarthy / Mayfield / Geno | | |
| Jaguars DEF | | Bengals / Browns | | |
| Shakir at flex | | Cooper / Tre Tucker | | |
| Diggs | | Cooper | | |
| Fannin, McLaughlin | | Strange / Gay | | |

**Could it have been won?** —

### What to learn

* What the reasoning got right:
* What it got wrong:
* Anything to change in how recommendations are made:
* Rules confirmed or contradicted this week:
