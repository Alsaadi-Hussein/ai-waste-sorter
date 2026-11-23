# Test plan

All tests run in the final imaging conditions: same camera and height, plain background, fixed LED lighting. Every attempt is saved automatically and also becomes training data.

| # | Test | How | Measure | Proposed pass criterion |
|---|---|---|---|---|
| 1 | Per-class accuracy | 10 different items per class, 3 shots each | Confusion matrix | ≥ 90 % per class |
| 2 | Lighting | Same 10 items: LED on / off / room light only | Change in probabilities | Decision unchanged |
| 3 | Position & orientation | Centre, edge, upside-down, crushed or folded | Decision, confidence | ≥ 85 % correct |
| 4 | Hard cases | Clear plastic, glass, foil, wet paper, food container with leftovers | Where it goes | Its own class or *Other*, never a wrong class |
| 5 | Empty frame | Capture with no item | Decision | *Other*, or HOLD once the IR trigger is wired |
| 6 | Repeatability | Same item 10 times in a row | Spread of probabilities | Same decision every time |
| 7 | Endurance | 100 consecutive cycles | `vcgencmd measure_temp`, throttling | No throttling, no freeze |
| 8 | Power | Official 27 W supply at full load | `vcgencmd get_throttled` | `0x0` |
| 9 | Speed | After persistent-camera change | IR trigger → decision | < 1 s |

Pass criteria are initial proposals, to be agreed with the AI team.

**Log per attempt:** attempt # · real item · true class · model decision · top probability · lighting · note · result folder
