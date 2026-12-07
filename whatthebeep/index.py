import os
import sys
import re
from datetime import datetime

BANNER_TEXT = 'NOW ACCESSIBLE AT: <a href="https://tinyurl.com/beepthewhat">tinyurl.com/beepthewhat</a>'
WRITE_HTML = False
N_ITEMS_PER_ROW = 3

def result_html(result):
    if result == "PASS":
        return '<font face="Courier New" color="green"><b>PASS</b></font>'
    return '<font face="Courier New" color="red"><b>FAIL</b></font>'


def read_metadata(meta_path):
    data = {}
    try:
        import yaml  # type: ignore
        with open(meta_path, 'r', encoding='utf-8') as fh:
            loaded = yaml.safe_load(fh)
            if isinstance(loaded, dict):
                for key, value in loaded.items():
                    data[str(key).strip().lower()] = value
                return data
    except Exception:
        pass

    try:
        with open(meta_path, 'r', encoding='utf-8') as fh:
            for line in fh:
                m = re.match(r'^\s*([A-Za-z_\-]+)\s*:\s*(.+)$', line)
                if m:
                    key = m.group(1).strip().lower()
                    value = m.group(2).strip()
                    if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
                        value = value[1:-1]
                    data[key] = value
    except Exception:
        pass

    return data


def main():
    if len(sys.argv) > 1:
        directory = sys.argv[1]
    else:
        directory = os.path.dirname(os.path.abspath(__file__))

    entries = []
    name_re = re.compile(r'^(\d{4})-(\d{2})-(\d{2})-(.+)$')

    for name in sorted(os.listdir(directory)):
        full_path = os.path.join(directory, name)
        if not os.path.isdir(full_path):
            continue

        m = name_re.match(name)
        if not m:
            continue

        yyyy, mm, dd = m.group(1), m.group(2), m.group(3)
        try:
            dt = datetime(int(yyyy), int(mm), int(dd))
        except ValueError:
            continue

        meta_path = os.path.join(full_path, 'metadata.yaml')
        if not os.path.isfile(meta_path):
            continue

        meta = read_metadata(meta_path)
        title = meta.get('title')
        result = meta.get('result')
        if title is None or result is None:
            continue

        result_norm = str(result).strip().upper()
        if result_norm not in ('PASS', 'FAIL'):
            continue

        entries.append({
            'dirname': name,
            'title': str(title),
            'result': result_norm,
            'date': dt,
            'display_date': dt.strftime('%d.%m.%y'),
        })

    entries.sort(key=lambda x: (x['date'], x['result'], x['title']), reverse=True)

    list_lines = []
    markdown_lines = []

    for e in entries:
        list_lines.append(f"{e['display_date']} [{result_html(e['result'])}] <a href=\"{e['dirname']}/\">{e['title']}</a><br>")

    # Generate Markdown table
    header = "| " + " | ".join([""] * N_ITEMS_PER_ROW) + " |"
    separator = "| " + " | ".join(["-"] * N_ITEMS_PER_ROW) + " |"

    markdown_lines.extend([header, separator])

    for i in range(0, len(entries), N_ITEMS_PER_ROW):
        row = entries[i:i + N_ITEMS_PER_ROW]

        # Pad incomplete rows with empty cells
        row += [None] * (N_ITEMS_PER_ROW - len(row))

        # Vehicle names
        titles = [
            f"**[{e['title']}]({e['dirname']}/)**" if e else ""
            for e in row
        ]
        markdown_lines.append("| " + " | ".join(titles) + " |")

        # Results
        results = []
        for e in row:
            if e:
                color = 'green' if e['result'] == 'PASS' else 'red'
                results.append(
                    f"**<span style=\"font-family: monospace; color: {color};\">{e['result']}</span>**"
                )
            else:
                results.append("")

        markdown_lines.append("| " + " | ".join(results) + " |")

        # Dates
        dates = [e['display_date'] if e else "" for e in row]
        markdown_lines.append("| " + " | ".join(dates) + " |")

        # Spacer row
        markdown_lines.append(header)

    list_html = "\n        ".join(list_lines)
    fail_count = sum(1 for e in entries if e['result'] == 'FAIL')
    total_count = len(entries)
    fail_pct = (fail_count / total_count * 100) if total_count else 0.0

    markdown = f'''---
layout: page
twitter_card:
  type: "summary_large_image"
  image: https://theyawninchihua.github.io/theyawninchihua/whatthebeep/banner.png
permalink: /whatthebeep/
title: "#WhatTheBeep"
description: "Evaluations of the rear seatbelt reminders in Indian cars."
---

The Yawning Chihuahua is informally and independently evaluating the rear seatbelt reminders of Indian cars.

[Upcoming and planned evaluations](https://docs.google.com/spreadsheets/d/1RCfIJbFmR5sRykJXorApUplgAejMV6CEHmzVpPRvpYM/edit?usp=sharing)  
[Suggest a vehicle for evaluation / Report an error](mailto:theyawningchihuahua@gmail.com)

## All evaluations

{chr(10).join(markdown_lines)}

(^) evaluation based on desktop research

## FAQs

### What is #WhatTheBeep?

#WhatTheBeep is an **informal, independent** consumer information project focusing on the behaviour of rear seatbelt reminders in Indian cars. The project independently evaluates the rear seatbelt reminders of Indian cars against its own simplistic [protocol](protocol.html). The project is not affiliated with any government, consumer testing agency, or manufacturer. Vehicle manufacturers are **not** involved in the evaluation process, **not** informed of the results ahead of publication, and **not** given the opportunity to respond to results before publication.

### What is the problem being targeted by #WhatTheBeep?

Despite being one of the most effective ways to reduce the risk of serious injury or death in a crash, seatbelt use in the rear seats in India remains poor (see [Bangalore Mirror](https://bangaloremirror.indiatimes.com/bangalore/others/its-time-to-buckle-up-now-says-study/articleshow/136468471.cms)).

Yet, by design, the rear seatbelt reminders now fitted to many Indian **cars don't beep when they should, or beep when they shouldn't.** Unlike some global consumer tests, current **Indian regulations and consumer tests do not require rear seatbelt reminders to have occupant detection** for compliance or credit, and only require an audible signal in a change-of-status event, i.e., when a rear occupant's seatbelt *becomes* unfastened while driving.

<iframe width="560" height="315" src="https://www.youtube.com/embed/yYrKh6DYGqM?si=7urVlsTSWs1B0FBL" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### What is required for a car to receive <span style="color: green;">PASS</span> in #WhatTheBeep?

Simply put, with respect to an unbelted occupant in the rear outboard seats, the car should **beep [if and only if](https://en.wikipedia.org/wiki/If_and_only_if) an occupant is sitting in the seat and is not belted.**

The criteria are formally defined in the [#WhatTheBeep protocol](protocol.html).

### How are cars selected for evaluation?
Most car models on sale on the Indian market are *eligible* (see [#WhatTheBeep protocol](protocol.html)), but due to time constraints, evaluation is being prioritised for car models recently launched, facelifted, or updated, as well as cars ridden by The Yawning Chihuahua from time to time (e.g. taxis).

If you would like a specific model to be considered for evaluation, please [send a request](mailto:theyawningchihuahua@gmail.com) to The Yawning Chihuahua. Please note that this does not guarantee the model will be evaluated.
- Requests from persons professionally affiliated with automotive component suppliers or competing vehicle manufacturers will be ignored.

You can keep track of the tentative status of upcoming evaluations [in this spreadsheet](https://docs.google.com/spreadsheets/d/1RCfIJbFmR5sRykJXorApUplgAejMV6CEHmzVpPRvpYM/edit?usp=sharing).

### I would like to report on #WhatTheBeep, should I know anything?

Thank you for your interest!

Kindly avoid reporting using language that suggests #WhatTheBeep is intended to replace safety regulations or consumer tests, or assess the overall safety level of the vehicle. It would also be much appreciated if, after publication, you could share a copy with *The Yawning Chihuahua* [via email](mailto:theyawningchihuahua@gmail.com) for bookkeeping purposes.

—TYC

[Back to home](../)
'''

    html = f"""<!DOCTYPE html>
<html>
    <head>
    <link rel="icon" type="image/x-icon" href="https://theyawninchihua.github.io/theyawninchihua/theyawninchihua.png">
    <!-- The type of card. "summary_large_image" shows a big image preview -->
    <meta name="twitter:card" content="summary_large_image">
    <!-- Your site's X handle (optional) -->
    <meta name="twitter:site" content="@theyawninchihua">
    <!-- The title of your page (max 70 characters) -->
    <meta name="twitter:title" content="#WhatTheBeep | The Yawning Chihuahua">
    <!-- A brief summary of your content (max 200 characters) -->
    <meta name="twitter:description" content="Evaluation of rear seat belt reminders of Indian vehicles.">
    <!-- The FULL URL to the image you want to show (must be absolute, not relative) -->
    <meta name="twitter:image" content="https://theyawninchihua.github.io/theyawninchihua/whatthebeep/banner.png">
    <font face="Verdana">
        <title>#WhatTheBeep | The Yawning Chihuahua</title>
        <center>
            <img src="../theyawninchihua.png" width="45"><br>
            <b>The Yawning Chihuahua</b><br>
            <a href="https://theyawninchihua.github.io/theyawninchihua">Home</a> | <a href="https://theyawninchihua.github.io/theyawninchihua/articles">Articles</a> | <a href="https://theyawninchihua.github.io/theyawninchihua/whatthebeep">#WhatTheBeep</a> | <a href="https://x.com/theyawninchihua">Twitter</a> | <a href="https://instagram.com/theyawninchihua">Instagram</a> | <a href="https://youtube.com/@theyawninchihua">YouTube</a>
        </center>
    </font>
    </head>
    <body bgcolor="beige">
    <font face="Verdana">
        <h1>#WhatTheBeep</h1>
        The Yawning Chihuahua independently evaluates the rear seatbelt reminders of Indian cars.

        <h2>All Rear Seatbelt Reminder Evaluations</h2>
        {list_html}

        <br><b>(^)</b> evaluation based on desktop research<br><br>

        <marquee scrollamount="20"><font color="green"><b>{BANNER_TEXT}</b></font></marquee><br><br>

        <h2>FAQs</h2>
        <h3>What is the problem being targeted by #WhatTheBeep?</h3>

        By design, the rear seatbelt reminders of many Indian <b>cars don't beep when they should, or beep when they shouldn't.</b> Current regulations and Indian consumer tests only consider the scenario when a rear occupant's seatbelt <i>becomes</i> unfastened while driving.

        <h3>What is required for a car to receive <font face="Courier New" color="green">PASS</font> in #WhatTheBeep?</h3>
        Simply put, with respect to an unbelted occupant in the rear outboard seats, the car should <b>beep <a href="https://en.wikipedia.org/wiki/If_and_only_if">if and only if</a> an occupant is sitting in the seat and is not belted.</b><br><br>
        
        The criteria are formally defined in the <a href="protocol.html">#WhatTheBeep protocol</a>. 

        <h3>What cars are selected for evaluation?</h3>
        In general most cars on the Indian market are <i>eligible</i> for #WhatTheBeep evaluation, subject to meeting basic sanity criteria defined in the <a href="protocol.html">#WhatTheBeep protocol</a>.

        However, in practice, the following vehicles are being treated as a priority:
        <ul>
            <li>Vehicles with a recent launch, facelift, or change to rear seatbelt reminder availability or behaviour</li>
            <li>Vehicles opportunistically ridden by The Yawning Chihuahua</li>
            <li>Vehicles <a href="mailto:theyawningchihuahua@gmail.com">requested by anyone</a> who is not affiliated with an automotive component supplier or competing vehicle manufacturer</li>
        </ul>

        You may find <a href="https://docs.google.com/spreadsheets/d/1RCfIJbFmR5sRykJXorApUplgAejMV6CEHmzVpPRvpYM/edit?usp=sharing">here an informal list of models</a> The Yawning Chihuahua is actively looking to evaluate.
        
        <h3>I would like to report on #WhatTheBeep, should I know anything?</h3>
        Thank you for your interest! You may include the following blurb or equivalent: <i>#WhatTheBeep is an <b>informal, independent</b> consumer information project focusing on the behaviour of rear seatbelt reminders in Indian cars.</i><br><br>
        
        Kindly avoiding reporting using language that suggests #WhatTheBeep is intended to replace safety regulations/consumer tests, or assess the overall safety level of the vehicle. It would also be much appreciated if, after publication, you could share a copy with <i>The Yawning Chihuahua</i> <a href="mailto:theyawningchihuahua@gmail.com">via email</a> for bookkeeping purposes.<br><br>

        -TYC<br><br>

        <a href="../">click to go back home</a>
    </font>
    </body>
</html>
"""

    output_path = ""
    if WRITE_HTML:
        output_path = os.path.join(directory, 'indexy.html')
        with open(output_path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(html)

    markdown_path = os.path.join(directory, 'index.md')
    with open(markdown_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(markdown)

    print(f'Generated {markdown_path} and {output_path}')


if __name__ == '__main__':
    main()