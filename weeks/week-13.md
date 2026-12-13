# Week 13

**Opponent:** Six Axis (team 8) · **Result:** Won · **Final score:** 95–65

Team: Team Auto Pick · Source: `yahoo_web.py sync 13` (web session),
fetched 2026-12-05T00:04Z (Fri Dec 4, 6:04 pm CST). Analysis run Fri Dec 4
~6:00–7:00 pm CST. Game times are Yahoo's (Central). The full sync worked this
week, matchup page included (the week 12 breakage is gone).

Analysis by: **Opus 5.5** (`claude-opus-5-5`), via `/start-sit`.

## Before

### Zero check

`lineup_check.py`: **2 slots score 0 unless changed, and one starter is Q.**

* **RB: Jonathan Taylor, IND bye.** Fix: add Devin Singletary (#2) before Sun 12:00 pm.
* **K: Spencer Shrader, IND bye.** Fix: add Chase McLaughlin (#4) before Sun 12:00 pm.
* **TE: Harold Fannin Jr., Q (concussion), locks Sun 12:00 pm.** No healthy TE
  on the bench (Strange Out, concussion). Fix: add Dalton Schultz and start him
  now; swap Fannin back if he clears (#3).
* Already locked: Xavier Worthy (bench), KC @ LAR Thursday, 8 points. Cannot be
  dropped this week. Opponent locked: Mahomes 12, Kyren Williams 2, Chiefs DEF 7.
* Earliest lock among my players: **Sun 12:00 pm.**

### Roster changes since the last log

* Week 12's moves were made (McCarthy for McGowan, Patriots for Chargers).
  Week 12 #7 (drop the worse QB Tuesday) was not done: Ward and McCarthy are
  both rostered. #5 below resolves it.
* New Outs: Strange (concussion), Dike (shoulder). Cooper is Out and NYJ is on
  bye. Harvey is IR-R: designated to return Dec 2, three full practices, not
  yet activated (research/week-13).

### Recommended lineup

| Slot | Player | Yahoo | Sleeper | Game (Central) | Change |
|---|---|---|---|---|---|
| QB | J.J. McCarthy | 15 | 17.3 | SF @ NYG, Sun 12:00 pm | — (#5) |
| WR | Chris Olave | 15 | 13.9 | GB @ NO, Sun 12:00 pm (indoor) | — |
| WR | Stefon Diggs | 14 | 13.1 | WAS @ TEN, Sun 12:00 pm (rain 100%, gusts 37) | — (rest DNP, no designation) |
| WR | Emeka Egbuka | 10 | 10.0 | LAC @ TB, Sun 12:00 pm | — |
| RB | Ollie Gordon II | 11 | 9.4 | MIA @ DEN, Sun 3:05 pm | — |
| RB | Devin Singletary (add) | 10 | 9.5 | SF @ NYG, Sun 12:00 pm | **IN** for Taylor (bye), #2 |
| TE | Dalton Schultz (add) → Fannin if cleared | 7 / 10 | 7.7 / 10.7 | HOU @ PIT Sun 7:20 pm / CIN @ CLE Sun 12:00 pm | **IN** as Fannin's fallback, #3 |
| W/R/T | Khalil Shakir | 10 | 9.4 | BUF @ NE, Sun 3:25 pm | — (#6) |
| K | Chase McLaughlin (add) | 9 | 9.0 | LAC @ TB, Sun 12:00 pm | **IN** for Shrader (bye), #4 |
| DEF | Bengals (add) | 8 | 7.5 | CIN @ CLE, Sun 12:00 pm | **IN** for Patriots, #1 |

**Projected total:** Yahoo 112 with Fannin (109 with Schultz) / Sleeper ~110.
Opponent: 21 locked + Yahoo 80 remaining = ~101 (Sleeper ~103). Yahoo's
header (118 vs 90) still counts Mahomes, Kyren and the Chiefs at their
projections and my two byes at 0. **Favorite by about 7–11.** Rule 7 does not
apply: ties go to the default (no change).

### Bench

| Player | Pos | Yahoo | Sleeper | Game | Status |
|---|---|---|---|---|---|
| Harold Fannin Jr. | TE | 10 | 10.7 | CIN @ CLE, Sun 12:00 pm | **Q**, concussion. Swap back to TE if cleared (#3) |
| RJ Harvey | RB | 0 | 9.6 | MIA @ DEN, Sun 3:05 pm | **IR-R**, ineligible until activated (#6) |
| Jonathan Taylor | RB | — | — | bye | |
| Xavier Worthy | WR | 5 | — | KC @ LAR, Thu | Locked, 8 |
| Chimere Dike | WR | 0 | — | WAS @ TEN | **O**, shoulder |
| Omar Cooper Jr. | WR | — | — | bye | **O** |

(Ward, Strange, Shrader and the Patriots dropped, see Transactions.)

### Recommendations made

| # | Recommendation | Reasoning at the time | Confidence | Followed? |
|---|---|---|---|---|
| 1 | **Stream the Bengals DEF (FA, immediate), drop the Patriots** | Rule 8. The Patriots face BUF at 26.5, the worst draw on the slate (S 4.5). Free-agent DEFs by opponent implied total: **Bengals vs CLE 16.8** (S 7.5, Y 8; CIN −7 on the road; CLE wind 12, gusts 26), **Bills vs NE 18.0** (S 7.9, Y 8; Maye Out, DeVito starts; BUF −8.5), Packers vs NO 19.0 (claim, W Dec 5), Cardinals vs PHI 20.5. The Broncos (MIA 10.0) are rostered. Bengals first on the rule's primary sort; the Bills are a coin flip behind them (backup QB). **Target met** (16.8 ≤ 18). | Moderate (coin flip vs Bills) | Yes (verified by re-sync 00:23Z) |
| 2 | **Add Devin Singletary (RB, NYG, FA, immediate), start at RB for Taylor (bye)** | Zero slot. Skattebo Out (calf), Tracy on IR (Sleeper), so Singletary is NYG's lead healthy back (Sleeper depth 2 behind the Out Skattebo). Y 10 / S 9.5, best FA RB in both. Next: Ekeler 7 / 7.4 (3–4 targets, 6–7 carries). **No usage history**: no touches in weeks 11–12, so the role is projected, not observed. Rule 2 rules out waiting on Harvey: his activation is not confirmed, and DEN inactives (1:35 pm) come after Singletary's noon lock. | Moderate | Yes |
| 3 | **Add Dalton Schultz (TE, HOU, FA), start him at TE now, Fannin to bench. If Fannin is cleared (Saturday announcement or CLE inactives ~10:30 am Sun), swap Fannin back to TE before 12:00 pm Sun** | Rule 2: Fannin is Q with a **concussion**. Limited Thu/Fri; Monken expects clearance, but an independent consultant decides (research/week-13). No healthy TE on the roster. FA TEs: Schultz 7 / 7.7 (5 targets, xFP 9 in week 12; SNF), Waller 7 / 7.5 (3 and 3 targets, xFP 5 and 4), Juwan Johnson 6 / 7.5 (1 target week 11, none week 12), Otton 6 / 6.6 (8 targets week 12). Schultz on volume (rule 5) and kickoff: SNF stays unlocked all day. **Against:** HOU @ PIT has rain 92% and gusts 36. Fannin over Schultz is ~3 points when cleared, so the swap back matters. | Moderate | Yes, Schultz at TE, Fannin on bench pending clearance |
| 4 | **Add Chase McLaughlin (K, TB, FA), drop Shrader** | Rule 9, bye cover. Y 9 / S 9.0, top FA K in both. TB implied 23.8 at home, 84°F, wind 8. Myers (SEA 29.0, Mon) 9 / 8.3 is noise. Drop Shrader rather than a skill player: kicker churn is noise, and McLaughlin can hold the job from week 14. | High | Yes |
| 5 | **QB: start McCarthy, drop Ward (rule 3). No Mayfield add** | Inside noise: McCarthy Y 15 / S 17.3, Ward 17 / 17.1, Mayfield (FA) 19 / 17.7, Nix (claim, W Dec 5) 19 / 19.4. Week 12's new tiebreak, volume and game script first: McCarthy 38+7 and 22+3 attempts+rushes, xFP 23 and 13, NYG +7. Ward 30+2 and 36+7, xFP 17 and 17, TEN +3.5 but **rain 100%, gusts 37 at TEN**. Mayfield 33+6 and 46+2, xFP 18 and 20, TB −6 (a favorite, so less script volume), perfect weather. Nix: actuals 12 and 3 the last two weeks, DEN −16.5 (blowout, fewer attempts), and a claim. Mayfield's Yahoo edge (+4) is the only real gap and Sleeper calls it +0.4. Coin flip; default no change. Ward goes because a roster spot is needed and rule 3 says no backup QB; the weather is the tiebreak between him and McCarthy. | Low (coin flip vs Mayfield) | Yes, Ward dropped |
| 6 | **RB2/flex pool: Gordon RB, Singletary RB, Shakir flex. If Harvey is activated, he stays on the bench** | One pool (rule 4): Harvey S 9.6 (if active), Singletary 9.5, Gordon 9.4, Shakir 9.4. Worthy locked. All inside noise. Gordon: 7 targets and 16 carries week 12 (xFP 17), but MIA is implied at **10.0**, a 16.5-point dog. Script means targets (rule 10), which is why he holds. Shakir: 9 and 6 targets, BUF 26.5 vs a backup QB. Harvey: first game back, committee behind Coleman (S 17.4), last targets known from week 5. Default no change; the activation is not confirmed (rule 11 analog). Coin flips. | Low | Yes |
| 7 | **No change at WR** | Olave 15 / 13.9 (15 and 11 targets), Diggs 14 / 13.1 (6 and 7; rest-day DNP, no designation; heavy rain and wind at TEN is a mild knock), Egbuka 10 / 10.0 (9 targets, xFP 16 week 12). Best FA WR: Keenan Allen 8 / 9.2. Dike Out, Cooper bye. | High | Yes |

### Transactions

| Add | Drop | Reasoning |
|---|---|---|
| Bengals DEF (FA, immediate) | Patriots DEF | #1. Before Sun 12:00 pm |
| Devin Singletary (RB, FA, immediate) | Cam Ward (QB) | #2, #5. Before Sun 12:00 pm |
| Chase McLaughlin (K, FA, immediate) | Spencer Shrader (K, bye) | #4. Before Sun 12:00 pm |
| Dalton Schultz (TE, FA, immediate) | Brenton Strange (TE, Out, concussion) | #3. Do it now; Schultz plays SNF but is the noon fallback for Fannin |

Kept: Dike (Out this week; 7 and 8 targets in weeks 11–12), Cooper (bye),
Harvey (likely activated), Worthy (locked, cannot be dropped).

All four transactions made Fri Dec 4 evening. Re-sync at 2026-12-05T00:23Z:
`lineup_check.py` reports no starter out, on bye or locked at 0. Yahoo now
projects 109 vs the opponent's 118 (theirs still counts Thursday at projection).

### Lock timing

* Thu Dec 3: KC @ LAR. Worthy (bench) 8. Opponent's Mahomes 12, Kyren 2, Chiefs DEF 7.
* **Sat Dec 5, ~3:00 pm:** DEN must activate Harvey by the 4 pm ET deadline. If
  he flips from IR-R in Yahoo, re-read #6 (still bench by default). CLE may
  announce Fannin's clearance.
* **Sun ~10:30 am:** noon inactives. **Fannin's status decides #3.** If active,
  Fannin to TE, Schultz to bench.
* **Sun 12:00 pm:** McCarthy, Olave, Diggs, Egbuka, Singletary, McLaughlin,
  Bengals, Fannin lock. All four adds must be done. Last moment to swap Fannin in.
* Sun 3:05 pm: Gordon (Harvey). Sun 3:25 pm: Shakir. Sun 7:20 pm: Schultz.
* Opponent still to play: Hampton, Meyers, Burden, Okonkwo, Kraft (noon);
  Pickens, Aubrey (Mon).

### What this was decided on

* **Roster/opponent/free agents:** `yahoo_web.py sync 13`, fetched
  2026-12-05T00:04Z, `meta.week` = 13 ✓. Free agents 266. The matchup page
  parsed normally.
* **Injuries:** Yahoo sync status, Sleeper `injury_status`, nflverse week 13
  (319 rows, practice statuses through Friday; only 7 rows carry a game status
  yet), all refreshed 2026-12-05T00:1xZ. Web search for Fannin and Harvey,
  cached in `research/week-13/fri-status.md`.
* **Projections and usage:** Sleeper week 13 league-scored (420 players; all
  rostered non-bye players mapped). Yahoo weekly projections. ffopportunity
  weeks 11–12 (week 13 has only the Thursday game), joined through the
  DynastyProcess crosswalk.
* **Lines/weather:** ESPN (DraftKings) and Open-Meteo, refreshed 00:1xZ. These
  forecasts are ~2 days out.
* **Not used, and why:** FantasyPros (no key). QBERT (parser broken).
* **Prior week graded?** Yes, in this session before the analysis: week 12 won
  158–110. The QB stream pick missed by 12 (Ward 26 on the bench), which added
  the game-script tiebreak used in #5.
* **DEF target (LESSONS rule 8 tracking):** met. Bengals face CLE at 16.8.
* **Research cached:** `research/week-13/fri-status.md`.

### Open questions / known unknowns

* Fannin's concussion clearance (Saturday or inactives).
* Harvey's activation and his share next to Coleman.
* Singletary has no recent usage. Whether NYG gives him the full load or splits
  with Desrosiers is unobserved.

## After

Filled 2026-12-12 from the Yahoo matchup page (`cache/yahoo/matchup_w13.json`,
fetched 2026-12-13T02:3xZ). Free agents come from Sleeper week 13 stats,
league-scored. Usage from ffopportunity week 13. (`/week-review`, run as
step 0 of the week 14 `/start-sit`)

The lineup played matched the recommendation. Fannin cleared and was swapped
back to TE; Schultz went to the bench. Harvey was activated Saturday and stayed
on the bench, as #6 said.

### Actual results

| Slot | Player | Proj (Yahoo / Sleeper) | Actual | Δ |
|---|---|---|---|---|
| QB | J.J. McCarthy | 15 / 17.3 | 17 | +2. 34 attempts, 2 rushes, xFP 20.2. The volume came; the efficiency did not |
| WR | Chris Olave | 15 / 13.9 | 1 | **−14.** 7 targets, xFP 13.4, actual 1.9. Bad luck on fair volume |
| WR | Stefon Diggs | 13 / 13.1 | 6 | −7. 5 targets, xFP 6.8. Rain and gusts at TEN |
| WR | Emeka Egbuka | 10 / 10.0 | 10 | 0. 7 targets |
| RB | Ollie Gordon II | 11 / 9.4 | 5 | −6. **2 targets, 7 carries, xFP 5.7** (week 12: 7 and 16, xFP 17.1). Doubtful for week 14 |
| RB | Devin Singletary (add) | 10 / 9.5 | 11 | +1. 2 targets, 8 carries, xFP 11.3 |
| TE | Harold Fannin Jr. (cleared) | 9 / 10.7 | 11 | +2. 9 targets |
| W/R/T | Khalil Shakir | 11 / 9.4 | 20 | +9. 7 targets, xFP 10.3 |
| K | Chase McLaughlin (add) | 9 / 9.0 | 10 | +1 |
| DEF | Bengals (add) | 8 / 7.5 | 4 | −4 |

**Actual total:** 95 vs projected ~109–112 (Yahoo). Opponent: 65 vs projected
~101. Bench: **Harvey 16**, Worthy 8 (locked Thursday), Schultz 1, Dike 0 (Out),
Taylor and Cooper (bye).

### Counterfactual

Free-agent numbers are Sleeper, league-scored. Rostered players are Yahoo.

| Started | Pts | Alternative | Pts | Verdict |
|---|---|---|---|---|
| Bengals DEF (#1) | 4 | Patriots 2 (replaced), Bills 6, Packers 9 (claim) | | +2 vs the DEF replaced. Hit, barely. Target met (CLE 16.8). The Bills coin flip lost by 2 |
| Singletary at RB for Taylor's bye (#2) | 11 | Ekeler 5 | | **+6. Hit.** +11 vs the empty slot |
| Schultz as Fannin's fallback, Fannin back when cleared (#3) | Fannin 11 | Schultz 1, Waller 12, Otton 10 | | **+10 vs leaving Schultz in. Hit (rules 2 and 6).** The conditional was written, the clearance came, the swap was made. Waller and Otton were noise |
| McLaughlin for Shrader (bye) (#4) | 10 | Shrader 0 (bye), Myers 13 | | +10 vs the bye. Hit as a bye cover; Myers 3 better is kicker noise |
| McCarthy, Ward dropped (#5) | 17 | **Ward 30**, Mayfield 21, Nix 28 (claim) | | **−13 vs Ward. Miss.** The game-script tiebreak picked the right volume (McCarthy xFP 20.2 vs Ward 14.3) and the wrong player. Ward beat his xFP by 12 in rain and 37 mph gusts |
| RB2/flex pool: Gordon RB, Shakir flex, Harvey bench (#6) | Gordon 5, Shakir 20 | Harvey 16 | | **Gordon over Harvey −11. Miss, coin flip** (9.4 vs 9.6, Harvey activation unconfirmed at decision time). Shakir over Harvey +4, hit |
| No change at WR (#7) | Diggs 6, Olave 1, Egbuka 10 | Keenan Allen 23 (FA) | | **−17 vs Allen at Diggs's slot. Miss on points, right on projection** (Diggs 14 / 13.1 vs Allen 8 / 9.2). Olave 1 on 7 targets was luck |
| Uncovered slots | — | — | | None. Every slot had a numbered call |

**Could it have been won?** Won by 30. Best legal lineup from the roster:
Harvey for Gordon (+11), 106–65. With every free-agent alternative on the
table taken (Ward, Allen, Packers, Myers), about 152. No call decided the week:
the opponent scored 65.

### What to learn

* What the reasoning got right: all three availability calls. The bye covers
  (Singletary +6 over the next RB, McLaughlin +10 over a 0) and the Fannin
  conditional (+10). Rule 2 with a written swap-back is now 5–1. The DEF
  target was met and the stream beat the DEF it replaced, if only by 2.
* What it got wrong: the QB stream again, and the RB2 coin flip. Ward has now
  outscored the chosen QB, or matched him, four weeks running: 25 vs Geno 25,
  26 vs McCarthy 14, 30 vs McCarthy 17. Every tiebreak tried (implied total,
  then game script, then weather) picked against him. He has beaten his xFP
  by 5–12 in each of his last four games. That is a small sample, but it is
  the only signal that has been right. Gordon's role collapsed in the game
  (2 targets, 7 carries), which nothing before kickoff showed.
* Anything to change in how recommendations are made:
  * **QB stream: retire the implied-total tiebreak (as LESSONS rule 3 said
    one more miss would), and stop weighting weather against a QB.** The
    sub-rule is 0–3 with one noise, −40. Treat streaming QBs inside the
    noise line as a coin flip, and break it on **recent actual production
    over the last four games**, not on the matchup. This is a low-confidence
    change made because every matchup-based tiebreak has failed; grade it
    the same way.
  * **Before dropping a QB, check his last four games against the one kept.**
    Ward was dropped in week 13 after outscoring McCarthy in week 12.
* Rules confirmed or contradicted this week: rule 2 confirmed (+10, Fannin).
  Rule 1 confirmed: two bye zeros fixed (+11, +10). Rule 3 pick sub-rule
  contradicted a third time (−13); implied-total tiebreak retired. Rule 4
  held (no unexamined slot). Rule 5: Gordon's week 12 volume was fine; the
  collapse came in the game. Rule 6 confirmed (the Fannin conditional).
  Rule 8: target met, +2; net +13 over 11 streams. Rule 9: bye cover, +10.
