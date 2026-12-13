---
source: every team's Yahoo matchup page, weeks 1–13 (`matchup?week=W&mid1=T`; weeks 1–11 fetched 2026-11-26, weeks 12–13 fetched 2026-12-13 ~02:50Z, cached as cache/yahoo/season_w{W}_t{T}.html, parsed to cache/yahoo/season_w1-13.json); Yahoo draft results (cache/yahoo/draft_round.html). Computed by research/season/benchmark.py
fetched: 2026-12-13T02:50Z
topic: Team Auto Pick against the other nine managers, weeks 1–13
week: 14
---

# Benchmark against the league, weeks 1–13

Updates `season-review-2026-11-26.md` (weeks 1–11) with weeks 12–13. Week 14
is in progress and not included. My weekly totals match every weekly log
(134, 119, 107, 133, 107, 110, 132, 83, 96, 96, 92, 158, 95), and the weeks
1–11 numbers reproduce the November review exactly.

## Answer

**Last in roster quality, about median at setting lineups, first at adding
players.** The 3–10 record is the draft.

| Measure | Mine | League median | Rank |
|---|---|---|---|
| Points per week | 112.5 | 127.6 | **10th** |
| All-play record | 32.5–84.5 (.278) | | **10th** |
| Best possible lineup per week (roster quality) | 126.2 | 143.7 | **10th** |
| Started points from players I drafted, per week | 71.1 | 103.2 | **10th** (9th is 89.9) |
| Started points from players I added, per week | 41.4 | 22.2 | **1st** (Pipefitters 41.2) |
| Lineup efficiency (actual ÷ best possible) | 89.1% | 89.4% | 6th |
| Points left on the bench per week | 13.7 | 15.5 | 3rd fewest |
| Actual minus a "start Yahoo's top projections" lineup, per week | −1.5 | −1.5 | 5th |
| Starters' actual minus Yahoo projection, per week | −5.7 | | 7th |
| Luck (wins minus all-play expected wins) | −0.6 | | 6th |

* **Roster quality explains the whole gap.** Drafted players are −32 a week
  against the median, and adds recover +19, so the roster nets about −13. The
  best possible lineup is −17.5 a week, last in the league. Lineup setting
  adds or loses nothing relative to the median manager.
* **Lineup decisions match Yahoo's projections, not beat them.** In 11 of 13
  weeks the lineup started was exactly the lineup Yahoo's projections would
  pick from the same roster. The two departures cost 15 (week 3, Sutton and
  Worthy over Shakir and Harvey) and 6 (week 9, Lamar locked at QB on IR).
  The +64 the weekly logs credit to availability calls is real against the
  alternatives named, but a manager who started Yahoo's top projections would
  have made the same calls. The edge came through adds: the start/sit
  process found the free agents (Brissett, Geno, the bye-week backs and
  kickers, the DEF streams) that the projection baseline then picked.
* **Luck is now close to neutral.** It was −1.7 wins through week 11 (losses
  by 2, 1, 3 and 11). Weeks 12–13 gave back +1.1: two wins with the
  league's lowest points against (110 and 65).

## Standings, weeks 1–13

All-play = record against every other team, every week (117 games). Exp W =
all-play rate × 13. Optimal = best lineup from that week's final roster with
the scores known. "vs proj lineup" = actual minus the points of the lineup
Yahoo's projections would have started from the same roster.

| Team | W-L | PF/wk (rk) | PA (rk) | All-play | Exp W | Luck | Optimal (rk) | Eff. (rk) | Left/wk | vs proj lineup /wk (rk) | Actual − proj /wk |
|---|---|---|---|---|---|---|---|---|---|---|---|
| We Stinks | 8-5 | 147.6 (1) | 1568 (10) | 82.5-34.5 | 9.2 | −1.2 | 2137 (1) | 89.8% (4) | 16.8 | −1.5 (6) | +10.8 |
| Let go of my Johnson | 8-5 | 145.4 (2) | 1758 (2) | 77.5-39.5 | 8.6 | −0.6 | 2061 (2) | 91.7% (1) | 13.2 | −2.0 (7) | +13.8 |
| Cougar Slayers | 8.5-4.5 | 134.3 (3) | 1644 (7) | 64.5-52.5 | 7.2 | +1.3 | 1921 (4) | 90.9% (2) | 13.5 | +0.6 (2) | +3.6 |
| Pipefitters 309 | 7-6 | 132.5 (4) | 1843 (1) | 68-49 | 7.6 | −0.6 | 1923 (3) | 89.6% (5) | 15.4 | −4.4 (9) | +3.5 |
| Dak to the Future | 6-7 | 128.2 (5) | 1639 (8) | 56.5-60.5 | 6.3 | −0.3 | 1882 (5) | 88.5% (8) | 16.6 | −1.3 (4) | −8.7 |
| Hay Ho | 6-7 | 127.1 (6) | 1651 (6) | 53-64 | 5.9 | +0.1 | 1831 (7) | 90.2% (3) | 13.8 | −0.2 (3) | −2.3 |
| Team Turf Toe | 7-6 | 126.2 (7) | 1655 (5) | 57-60 | 6.3 | +0.7 | 1854 (6) | 88.5% (9) | 16.5 | −2.5 (8) | −7.9 |
| Six Axis | 6-7 | 122.3 (8) | 1752 (3) | 54.5-62.5 | 6.1 | −0.1 | 1793 (9) | 88.7% (7) | 15.6 | +0.8 (1) | −4.2 |
| Orton's BloodyFinger | 5.5-7.5 | 116.5 (9) | 1687 (4) | 39-78 | 4.3 | +1.2 | 1811 (8) | 83.6% (10) | 22.8 | −7.4 (10) | −6.6 |
| **Team Auto Pick** | **3-10** | **112.5 (10)** | 1605 (9) | **32.5-84.5** | 3.6 | −0.6 | **1640 (10)** | 89.1% (6) | 13.7 | −1.5 (5) | −5.7 |

* **No manager beats Yahoo's projections by much.** The best is +0.8 a week,
  the median −1.5. Start/sit skill is a small lever in this league for every
  team. The spread between teams is roster quality (optimal 1640 to 2137).
* **The top two score +11 to +14 a week over their starters' projections.**
  Mine score −5.7. Some of that is roster (stars beat projections in big
  games), some is luck (Lamar hurt on his first snap in week 8, Olave's 1
  point on 7 targets in week 13).

## Where the started points came from (per week)

"Drafted" = drafted by this team (DEF matched by NFL team). "Added" = waiver
pickups plus players another team drafted.

| Team | R1–3 | R4–8 | R9–16 | Drafted | Added | PF/wk |
|---|---|---|---|---|---|---|
| We Stinks | 47.2 | 53.8 | 39.1 | 140.2 | 7.5 | 147.6 |
| Let go of my Johnson | 39.2 | 33.0 | 52.5 | 124.8 | 20.6 | 145.4 |
| Cougar Slayers | 50.7 | 48.9 | 24.2 | 123.8 | 10.5 | 134.3 |
| Six Axis | 35.2 | 43.5 | 33.7 | 112.4 | 9.9 | 122.3 |
| Hay Ho | 41.0 | 47.8 | 16.0 | 104.8 | 22.3 | 127.1 |
| Team Turf Toe | 47.1 | 35.4 | 19.2 | 101.6 | 24.5 | 126.2 |
| Orton's BloodyFinger | 44.2 | 23.5 | 26.7 | 94.5 | 22.0 | 116.5 |
| Pipefitters 309 | 34.5 | 27.5 | 29.4 | 91.4 | 41.2 | 132.5 |
| Dak to the Future | 23.7 | 49.0 | 17.2 | 89.9 | 38.2 | 128.2 |
| **Team Auto Pick** | **30.7** | **25.4** | **15.0** | **71.1** | **41.4** | 112.5 |
| median | 40.1 | 39.4 | 25.5 | 103.2 | 22.2 | 127.6 |

Every round group is last or near last: rounds 1–3 (Achane's ACL), 4–8
(Lamar's injuries, Harrison, Sutton) and 9–16 (Dowdle, Pittman, Wright). The
draft review (`draft-review.md`) has the pick-by-pick detail. Pipefitters
show the same shape (91 drafted, 41 added) and finish 4th on points, because
their drafted core is 20 a week better.

## Started points per week by slot

| | QB | RB | WR | TE | W/R/T | K | DEF |
|---|---|---|---|---|---|---|---|
| Team Auto Pick | **15.7** (10th) | 24.9 (6th) | **34.2** (9th) | 9.0 (5th) | 11.2 (5th) | 9.8 (2nd) | 7.7 (4th) |
| median | 20.7 | 29.5 | 41.0 | 8.8 | 11.0 | 8.8 | 7.3 |

QB −5.0, WR −6.8 and RB −4.6 a week, about −16 together: the whole gap to
the median team. TE, flex, K and DEF, the slots streamed or managed weekly,
are at or above the median.

## Week by week

"Proj lineup" = the lineup Yahoo's projections would have started from that
week's final roster.

| Wk | PF | Opp | Result | Rank of 10 | Optimal | Left | Proj lineup | Mine − proj | League median |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 134 | 159 | L | 7 | 145 | 11 | 134 | 0 | 144.0 |
| 2 | 119 | 178 | L | 5 | 126 | 7 | 118 | +1 | 117.0 |
| 3 | 107 | 135 | L | 9 | 125 | 18 | 122 | **−15** | 130.0 |
| 4 | 133 | 162 | L | 6 | 168 | 35 | 133 | 0 | 137.0 |
| 5 | 107 | 109 | L | 10 | 122 | 15 | 107 | 0 | 151.0 |
| 6 | 110 | 111 | L | 7 | 121 | 11 | 109 | +1 | 118.0 |
| 7 | 132 | 121 | W | 3 | 135 | 3 | 132 | 0 | 121.0 |
| 8 | 83 | 143 | L | 10 | 94 | 11 | 83 | 0 | 126.0 |
| 9 | 96 | 110 | L | 10 | 108 | 12 | 102 | **−6** | 126.0 |
| 10 | 96 | 99 | L | 10 | 105 | 9 | 96 | 0 | 142.0 |
| 11 | 92 | 103 | L | 9 | 104 | 12 | 92 | 0 | 123.5 |
| 12 | 158 | 110 | W | 3 | 174 | 16 | 158 | 0 | 142.5 |
| 13 | 95 | 65 | W | 8 | 113 | 18 | 95 | 0 | 111.0 |

## Weeks 12–13 alone

126.5 a week, **5th of 10** (median 126.0): 3rd in week 12, 8th in week 13.
Adds produced 61.5 a week (1st): the QB, both RBs in week 13 (Gordon,
Singletary), Diggs, and every K and DEF were adds. Every slot ranked 2nd–6th, QB
included. Lineup efficiency 88.2% (7th), with Harvey's 16 and Ward's 26 on
the bench. Two weeks is too small to call a trend; it shows the in-season
roster can score at the league median.

## Caveats

* "Optimal" uses each week's final roster, so it ignores locks and counts
  players added after their games. That overstates what was achievable for
  every team equally.
* Player `status` on these pages is the status when the page was fetched,
  not that week's, so it is not used. A player who did not play scores 0 and
  drops out of the optimal lineup on his own.
* Yahoo's projections on a finished week's page may have been updated after
  lock (inactives zeroed), so the "proj lineup" baseline has some late
  information. It is a slightly generous benchmark.
* The "vs proj lineup" baseline starts from the same roster, so it measures
  start/sit only. Adds made because of the weekly analysis show up in the
  "Added" column, not here.
