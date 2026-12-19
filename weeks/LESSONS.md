# Lessons

Every rule the weekly log has produced, in one place. Each entry names the week
that produced it and how it has done since. Read this before any lineup or
waiver recommendation. When an `After` section ends with "Anything to change",
add or update the rule here in the same turn.

Point values are the counterfactual from the `After` sections: what the call
scored minus what the alternative scored. "Noise" means a gap under 2 points.

## Rules in force, by importance

### 1. Run the zero check first

A starter whose status is IR, O, D or Q, whose game locks before the user's next
lineup session, is the first thing to report. Give the lock time and the one
move that prevents a 0. Run `lineup_check.py` before any analysis.

* Origin: week 9 and the add/drop review (2026-11-07). Lamar Jackson (IR)
  stayed in the QB slot through the Thursday lock. **0 at QB against the first-place team.**
* Tally: 1 miss, −22 (Shough scored 21.7). Week 9 was lost by 14.
* Added week 9: when the roster has no healthy QB, do not defer the add. Enter
  the add or the claim in the same session. The week 9 plan to add a QB on
  Tue/Wed was not carried out. Lamar was still at QB on Thu Nov 12.
* Week 10: confirmed. Geno was added for Lamar before the Sunday lock (+5 vs a 0).
* Week 11: confirmed. Two zero slots (Fannin bye, Robinson IR) fixed Saturday night, +4 and +3 vs a 0.
* Week 13: confirmed. Two bye zeros (Taylor, Shrader) fixed Friday, +11 and +10 vs a 0.
* Week 14: confirmed. Harvey in for Gordon (D, did not play), +14.

### 2. Choose the fallback as if the questionable starter is out, and put it in now

When a starter is Q or D, decide the fallback on its own merits, not against
the hope that the starter plays. Then make the move before the earliest lock.
If the starter clears, swap back.

* Origin: week 6 (Rodgers passed over because "Lamar might play"; Lamar sat,
  Brissett 6, Rodgers 20, lost by 1). Confirmed week 7 (Cooper in for Egbuka
  on Wednesday; Egbuka Out, Cooper 22, margin of victory). Confirmed week 8
  (Shakir in for Egbuka on Wednesday; Egbuka inactive).
* Tally: 1 miss (−14), 3 hits (+22, +11, +6). Week 10: Shakir in for Cooper
  (Q), and Cooper was Out. Week 13: Schultz in for Fannin (Q, concussion),
  Fannin swapped back when cleared, +10 over leaving the fallback in.

### 3. The waiver wire is the backup QB

Do not roster a second QB. In a 1-QB, 10-team league with unlimited adds there
is always a 17–20 point QB available. The condition is rule 1: the add must
happen before the lock.

* Origin: week 4 (no backup for Lamar, Q), confirmed week 5 (Brissett add +29
  vs Lamar inactive) and the add/drop review.
* Tally: 3 right, 0 wrong. The week 9 zero was a rule 1 failure, not a rule 3 failure.
  Week 8 did not test it: Lamar was active and was hurt on his first snap. No
  backup, rostered or free agent, can replace a starter after his lock.
* Week 10: a 17–21 point QB was available (Watson 21.4 and Lock 19.6 as immediate
  adds), as the rule says. The pick, Geno, scored 5. Lost by 3.
* **Picking among streaming QBs (added week 10):** when several are inside the
  noise line, certainty (immediate add vs claim) decides only between a
  claim and an add. Between immediate adds, break the tie on implied team total
  and wind, then on the last two weeks of xFP. Tally: 0–1 (week 10, −15),
  then noise (week 11: Ward 25 vs Geno 25.4 and Herbert 26.4). Week 12: −12
  (McCarthy 14 over Ward 26; projections favored McCarthy by 2.7).
* **Game script before implied total (added week 12):** a big underdog's QB
  gets the attempts. When the projection gap is inside about 3, rank on the
  last two weeks of pass attempts plus rushes and xFP, and treat a
  double-digit spread as a plus for the trailing QB's volume. Implied total
  breaks the tie only after that. Week 12: TEN +14.5, Ward 36 attempts and 7
  rushes; NYG led, McCarthy threw 22 times. Week 13: −13 (McCarthy 17 over
  Ward 30). The volume tiebreak was right about volume (McCarthy 34
  attempts, xFP 20.2 vs 14.3) and wrong about points. **Sub-rule tally: 0–3,
  one noise, −40. The implied-total, game-script and weather tiebreaks are
  retired (see Retired).**
* **Recent production (added week 13, low confidence):** streaming QBs
  inside the noise line are a coin flip. Break it on actual league points
  over the last four games, not on the matchup. Before dropping one of two
  rostered QBs, compare their last four games. Origin: Ward outscored or
  matched the pick three times running and beat his xFP by 5–12 each game.
  Tally: 0–1 (week 14, −35).
* **Use the median, not the mean (added week 14, low confidence):** Milton
  (13, 6, 37, 14) and Mayfield (8, 23, 17, 21) tied on the four-game mean, and
  one game carried Milton's. Milton scored 1, Mayfield 36. Compare medians,
  then pass attempts. **QB stream picks overall: 0 hits, 4 misses, 1 noise, −75.**

### 4. Rank every eligible player for every unlocked slot, as one pool

Do not take any slot as given. RB2 and flex are one pool; WR2, WR3 and flex are
one pool. The biggest misses came from slots nobody examined.

A player benched by a swap at his own position stays in the flex pool. Rank him
for flex before the analysis ends (week 8: Fannin).

* Origin: week 5 (Harvey 0 at RB2, Gordon 14 on the bench, never compared;
  lost by 2). Repeated week 6 (Wilson 5 at RB2 vs Shakir 13; lost by 1) and
  week 4 (Wilson 26 on the bench, projected 5).
* Tally: 5 misses from unexamined slots, −44 (weeks 2, 4, 5, 6, 8). Zero hits,
  because an unexamined slot cannot be a hit. Week 8: the TE call benched Fannin
  (10.7) and the flex stayed with Worthy or Harvey (9.0, 8.3). The user moved
  Fannin to flex, and he scored 23. The points are in the TE tally.
* Week 10: McGowan (RB, flex-eligible, bench) was left out of the flex pool
  and scored 13 to Robinson's 4. He projected last (6.8), so the result was
  luck, but the pool must list every flex-eligible bench player, RBs included.
* Week 11: no unexamined slot. The best legal lineup (Dike and Worthy over Diggs
  and Egbuka, +12) came from examined coin flips and a projection hold, not a gap.

### 5. Check usage for every starter, not only the contested ones

Before scoring, pull the last two weeks of targets, carries and snap share for
every starter (ffopportunity xFP covers this). A starter whose volume has
collapsed is a swap candidate even when his projection has not moved.

* Origin: week 6 (Fannin 1 and 1 on 4 and 3 targets, no TE screened either
  week; Wilson 27 of 85 snaps). Week 7: Fannin's targets came back and the
  rule said hold. Right.
* Tally: 1 miss (−10, Fannin), 1 hold confirmed.

### 6. A lineup with a pending claim is conditional

Write the lineup as "if X clears, he starts at flex over Y". When a claim
clears or a status changes after the analysis, re-run the affected slots
before lock.

* Origin: week 2 (Worthy claim cleared Saturday, flex never re-examined,
  Dowdle 6 vs Worthy 13).
* Week 13: "Fannin back to TE if cleared" written and followed, +10.
* Tally: 1 miss (−7), 2 confirmed. Week 10: "Fannin to TE if active" was
  written as a conditional and followed (+8). Week 8: the Robinson claim cleared and
  Harvey went on IR on Oct 31. The user re-ran the slots (Fannin to flex),
  +12 over the written plan. The re-run is not in the log.
* Week 11: Dike was added after the lineup was set, but he was already ranked in
  the WR3 pool as a free agent, so a re-run would not have changed the call.

### 7. Break ties toward ceiling when the projection says underdog by 10 or more

The default is no change, and gaps under 2 are noise. The exception is a week
where the projected margin is large: then a close loss and a big loss count the
same, so take the higher-variance side of a coin flip at the weakest slots.

* Origin: week 4 outlook, applied in weeks 6, 8 and 9.
* Tally: not yet graded as a rule. Week 8 cannot grade it: lost by 60, so no
  tiebreak mattered. Week 9: not applied, no coin flip was broken toward ceiling.
  Week 11: applied at flex (Shakir on BUF's 30.5, +3) and TE (Strange over
  Goedert, noise). Week 12: cited at QB (McCarthy's rushing, −12, the
  projections decided it more than rule 7) and WR3 (Egbuka, +12). +3 so far.
  Week 14: Shakir held at flex (+17 over Cooper), also the no-change default.

### 8. Stream DEF every week for ceiling (user decision, 2026-11-07)

Always screen free-agent DEFs. Rank by opponent implied total (18 or under is
the target), opposing QB (backup, rookie, turnover-prone), then home favorite.
Recommend the best one even inside the noise bar.

* Origin: add/drop review. Streams scored 47 in weeks 2–8 (6.7 a week) vs 55
  for holding the Steelers. About break-even.
* Tally vs the DEF replaced: wk2 −8, wk3 +3, wk4 +6, wk5 −9, wk6 −2, wk7 −1,
  wk8 +10. **Net −1 over 7 streams.** The implied-total signal was right in
  weeks 4, 8 and 9 and wrong in week 5. Week 9: Giants 13 vs Commanders 6, +7.
  **Net +6 over 8 streams.** Week 8 confirmed in the `After` section
  (Commanders 13, Browns 3). Week 11: Chargers 1 vs Giants 8, −7. **Net −1
  over 9 streams.** Week 12: Patriots ~12 vs Chargers ~0 (target met, LAC
  16.5 with a backup QB), +12. **Net +11 over 10 streams.** Week 13:
  Bengals 4 vs Patriots 2, +2 (target met, CLE 16.8). **Net +13 over 11
  streams.** Week 14: Jaguars 9 vs Bengals 15, −6 (target met, PIT 15.5).
  **Net +7 over 12 streams.** Target met: +8 in 3. Target not met: −7 in 1.
* **Track separately (added week 11):** streams where a free-agent DEF faced an
  implied total of 18 or under, and streams where none did. In week 11 none did
  (best was NYJ 19.75), and the stream lost 7. Say in the Before section which
  case applies. If the "none met it" streams keep losing, bring it to the user,
  since rule 8 is their decision.

### 9. Kicker churn is noise

Change kickers only for a bye, a dome-vs-wind gap, or a large implied-total gap.

* Origin: add/drop review. Five K moves, net about +11, all from the week 6 bye cover.
* Tally: wk2 −9 (1-point gap, variance), wk6 +16 (bye), wk7 0, wk8 −6
  (rest-of-season bet; Shrader 1, Bates 7). Confirmed week 8. Week 9: Shrader held, 16. Week 10: held, 8. Week 11: locked Thursday (3), no call.
  Week 13: McLaughlin for Shrader (bye), +10 vs the 0. Myers (FA) 13, +3, noise-tier.
  Week 14: McLaughlin held, 3; Gay (FA) 14, −11, a 1-point projection gap.

### 10. Judge RBs in full PPR on targets per game, not snap share

A passing-down back on 36% of snaps with 7 targets is a full-PPR starter. The
same back with 1 target scores 0. Check targets, and treat the floor as zero.

* Origin: week 3 (Harvey 7 targets on 36% snaps, benched for Worthy, −6).
  Week 4 Harvey 10 targets, 18. Week 5 Harvey 1 target, 0.
* Tally: 1 miss (−6), then rule 4 took over.

### 11. A lean that rests on a teammate being out is weak until he is ruled out

If the case for X is "his teammate is Q", re-check at the last status update.
If the teammate is active, drop the lean back to the projections.

* Origin: week 3 (Shakir over Sutton on BUF's Q receivers; DJ Moore played,
  10 targets, Shakir 1, Sutton 7).
* Tally: 1 miss (−6).

### 12. Separate what was read from what was recalled

Model knowledge of the 2026 season is unreliable. Say when a claim rests on
memory. Never invent a depth chart, snap share or injury.

* Origin: project rule from day one. No graded miss attributed to it yet.

## What the tally says

**Bench-tier WR3, TE and flex tiebreaks are coin flips.** Eighteen graded WR3
and flex calls in weeks 1–8 between players projected 8–11 netted −16: 5 right,
6 wrong, 7 noise. The week 8 TE tiebreak (Strange over Fannin, tied
projections) lost 16. The usage tiebreaker (targets) went 1–1 on Shakir vs Sutton, then 1–1
again. Spend the analysis on rules 1–5. Make the tiebreak call, state it as a
coin flip, and move on.

**The expensive misses were slots nobody looked at**, not tiebreaks that went
the wrong way: Harvey 0 (week 5, −14), Rodgers not added (week 6, −14), Lamar
locked (week 9, about −18). Weeks 5 and 6 were lost by 2 and 1.

**Availability calls are where the advice has earned its keep:** Brissett for
Lamar +29, Cooper for Egbuka +22, Harvey and Gordon for Achane +18. Those are
rules 1–3.

## Retired

* **Implied total, game script and weather as QB stream tiebreaks** (weeks
  10, 12 and the week 13 log). 0–3 with one noise, −40. Each picked against
  Ward, who outscored the pick each time. Replaced by recent production
  (rule 3), which is itself unproven.

* **Treat Sutton's projections skeptically** (week 4). Sutton was dropped in week 8.
* **DEF correlation with my own players as a tiebreaker** (weeks 1 and 7). It
  cost 5 in week 7 (Browns 5, Vikings 10) and nothing in week 1. Rule 8 ranks
  by matchup instead.
* **Hold DEF unless the gap beats 2 and a second signal agrees** (week 2).
  Replaced by rule 8 on 2026-11-07.
