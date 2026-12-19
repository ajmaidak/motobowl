# Week 15

**Opponent:** none (Yahoo shows "Bye") · **Result:** n/a · **Final score:** —

Team: Team Auto Pick (3–11, 10th of 10, season over) · Source: `yahoo_web.py
sync 15` (web session), fetched 2026-12-19 ~3:10 pm CST. Analysis run Sat Dec
19, 3:10–3:30 pm CST. Game times are Yahoo's (Central).

Analysis by: **Opus 5.5** (`claude-opus-5-5`), via `/start-sit`.

## Before

### No game to win

The week 15, 16 and 17 matchup pages all show a bye for team 9. The other three
consolation teams (7th to 9th) also have byes in week 15. A lineup scores
points against nobody unless the commissioner adds a consolation matchup.

### Zero check

`lineup_check.py`: no starter is out, on bye or locked at 0. Earliest lock is
Joe Milton, Sat 4:00 pm.

### Lineup: leave it as it is

| Slot | Player | Yahoo | Sleeper | Game (Central) | Change |
|---|---|---|---|---|---|
| QB | Joe Milton | 12 | 11.1 | SEA @ PHI, Sat 4:00 pm | — (#1) |
| WR | Chris Olave | 14 | 13.4 | NO @ TB, Sun 12:00 pm | — |
| WR | Stefon Diggs | 13 | 11.7 | ATL @ WAS, Sun 12:00 pm | — |
| WR | Emeka Egbuka | 10 | 11.3 | NO @ TB, Sun 12:00 pm | — |
| RB | Jonathan Taylor | 16 | 19.2 | IND @ TEN, Sun 12:00 pm | — |
| RB | RJ Harvey | 10 | 10.5 | DEN @ LV, Sun 3:25 pm | — |
| TE | Harold Fannin Jr. | 10 | 10.7 | CLE @ NYG, Sun 12:00 pm | — |
| W/R/T | Khalil Shakir | 11 | 11.0 | CHI @ BUF, Sat 7:20 pm | — |
| K | Chase McLaughlin | 9 | 8.5 | NO @ TB, Sun 12:00 pm | — |
| DEF | Jaguars | 5 | 5.3 | JAX @ HOU, Sun 12:00 pm | — (#2) |

**Projected total:** Yahoo 110 / Sleeper 113. No opponent.

Best bench options: Cooper 9 / 10.2, Gordon 11 / 10.1 (Q, ankle, limited).
Neither beats a starter by more than noise.

### Recommendations made

| # | Recommendation | Reasoning at the time | Confidence | Followed? |
|---|---|---|---|---|
| 0 | **Make no adds or drops** | Nothing to gain, and six teams are still in the playoffs. An add or a drop changes the pool they choose from. | High | |
| 1 | Paper pick, QB: **Mayfield** over Milton | Mayfield 20 / 20.8 vs Milton 12 / 11.1 (PHI implied 14.5, 11.5-point dog). Geno is level on projection (19 / 21.4). Median of the last four games: Mayfield 22, Geno 15. This tests the week 14 median rule. | High over Milton, low over Geno | Paper only |
| 2 | Paper pick, DEF: **Steelers** over the Jaguars | BAL implied 19.0 at PIT; the Giants (CLE 19.2) are the coin flip. Jaguars face HOU at 22.5. **Target of 18 not met.** 7 / 7.2 vs 5 / 5.3. | Low | Paper only |

### Transactions

None recommended.

### What this was decided on

* **Roster/free agents:** synced Dec 19, `meta.week` = 15, free agents in the
  `S_PW_15` view (266). `sync 15` stopped at the matchup page because a bye has no
  second team, so free agents were fetched separately. `data/opponent-roster.json`
  is still week 14.
* **Injuries:** Yahoo status, Sleeper, nflverse week 15 (353 rows), refreshed at
  the same time. Diggs is DNP with no designation, as in weeks 12–14.
* **Projections, lines:** Sleeper week 15, Yahoo, ESPN (DraftKings), same age.
* **Not used:** FantasyPros (no key), QBERT (broken), web search (nothing to decide).
* **Prior week graded?** Yes, this session: lost 129–142.

## After

Paper grade only. Fill from Sleeper week 15 stats.

| Pick | Pts | Alternative | Pts | Verdict |
|---|---|---|---|---|
| Mayfield (median rule) | | Milton / Geno | | |
| Steelers DEF (target not met) | | Jaguars / Giants | | |
