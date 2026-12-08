---
layout: page
description: "Publication of new #WhatTheBeep result(s)."
title: "MG's Windsor EV impresses with enhanced rear seatbelt reminder as Toyota Innova Hycross disappoints again"
twitter_card:
    type: "summary_large_image"
    image: https://theyawninchihua.github.io/theyawninchihua/articles/N202612091/banner.png
---

**09.12.2026**

![Banner](banner.png)

As 2026 draws to a close, The Yawning Chihuahua investigates the rear seatbelt reminders of two more Indian-market cars. The latest cars evaluated under [#WhatTheBeep](../../whatthebeep/) are the [MG WINDSOR EV](../../whatthebeep/2026-12-09-WINDSOREV-Commute38kWh/) and the facelifted [Toyota INNOVA HYCROSS](../../whatthebeep/2026-12-09-INNOVAHYCROSS-ZX20Hybrid/).

## MG Windsor shows mass-market cars need not have compromised rear seatbelt reminders

Tested in person in its bare-bones, fleet-friendly 'Commute' variant [launched earlier this year](https://www.autocarindia.com/car-news/mg-windsor-commute-taxi-variant-launched-at-rs-13-49-lakh-439507), the [MG WINDSOR EV](../../whatthebeep/2026-12-09-WINDSOREV-Commute38kWh/) reveals a rear seatbelt reminder that audibly alerts unbelted occupants exactly when it should. The [WINDSOR EV](../../whatthebeep/2026-12-09-WINDSOREV-Commute38kWh/)'s rear seats have occupant detection, and its audible signal engages when an occupant is detected in the second row and has not fastened their seatbelt. The [WINDSOR EV](../../whatthebeep/2026-12-09-WINDSOREV-Commute38kWh/) passes all four [#WhatTheBeep testcases](../../whatthebeep/protocol.html), and receives a <span style="color: green;">**PASS**</span> overall under [#WhatTheBeep](../../whatthebeep/).

<iframe width="560" height="315" src="https://www.youtube.com/embed/TpWwYKOqjio?si=lmxzOB0fPr9fcLHm" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>


## Facelift fails to improve Toyota Innova Hycross' rear seatbelt reminder

[Evaluated earlier this year](../N202609181/) based on an in-person test, the [pre-facelift Toyota INNOVA HYCROSS](../../whatthebeep/2026-09-18-INNOVAHYCROSS-ZX20Hybrid/) was found to have a rear seatbelt reminder that lacked occupant detection and failed to audibly alert unbelted occupants in the second row unless a belt changed status.

The [Toyota INNOVA HYCROSS](../../whatthebeep/2026-12-09-INNOVAHYCROSS-ZX20Hybrid/) has since [been facelifted](https://www.autocarindia.com/car-news/toyota-innova-hycross-facelift-launched-at-rs-1959-lakh-441417), and The Yawning Chihuahua has confirmed using its documentation that the rear seatbelt reminder behaves the same way it did before. Based on this information as well as the in-person test of the pre-facelift model, the facelifted [Toyota INNOVA HYCROSS](../../whatthebeep/2026-12-09-INNOVAHYCROSS-ZX20Hybrid/) fails two of four [#WhatTheBeep testcases](../../whatthebeep/protocol.html), and is awarded a <span style="color: red;">**FAIL**</span> again.

<iframe width="560" height="315" src="https://www.youtube.com/embed/b7MmjAEMj7A?si=uFObV-gJpAc4RVD0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

**Behaviour of second-level warning in the 2nd-row outboard seats**

| Testcase                         | Description                            | [MG WINDSOR EV](../../whatthebeep/2026-12-09-WINDSOREV-Commute38kWh/) | [Toyota INNOVA HYCROSS](../../whatthebeep/2026-12-09-INNOVAHYCROSS-ZX20Hybrid/) |
| -------------------------------- | -------------------------------------- | ------------------------------------------- | ------------------------------------------- |
| ![Testcase 1](../../whatthebeep/testcase_1.png) | occupant does not fasten seatbelt      | <span style="color: green;">**audible signal**</span>  | <span style="color: red;">**no audible signal**</span>   |
| ![Testcase 2](../../whatthebeep/testcase_2.png) | occupant takes off seatbelt            | <span style="color: green;">**audible signal**</span>  | <span style="color: green;">**audible signal**</span>   |
| ![Testcase 3](../../whatthebeep/testcase_3.png) | seatbelt not fastened on an empty seat | <span style="color: green;">**no audible signal**</span>   | <span style="color: green;">**no audible signal**</span>   |
| ![Testcase 4](../../whatthebeep/testcase_4.png) | seatbelt taken off on an empty seat    | <span style="color: green;">**no audible signal**</span>   | <span style="color: red;">**audible signal**</span>   |
| | | <span style="color: green;">**PASS**</span> | <span style="color: red;">**FAIL**</span> |

More information about results, datasheets, sources of information, and evaluation criteria are at the following links:

- [All you need to know about #WhatTheBeep](../../whatthebeep/)
- [Datasheet for MG WINDSOR EV](../../whatthebeep/2026-12-09-WINDSOREV-Commute38kWh/)
- [Datasheet for Toyota INNOVA HYCROSS](../../whatthebeep/2026-12-09-INNOVAHYCROSS-ZX20Hybrid/)

-TYC

[click to go back to articles](../)
