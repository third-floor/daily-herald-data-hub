---
title: Archive Weather: a working map, shareable forecasts, theme examples and editable rules
date: 2026-12-21
tags: widgets, places, dates
summary: Archive Weather now has a working map, with about half the dated photographs placed by a generated gazetteer. It opens on today's date, shares any forecast as a link, shows example photographs per theme, and lets the theme rules be edited and exported. Fifteen things were checked and thirteen bugs fixed.
---
Archive Weather is the playful tool of the hub. It "forecasts" the archive's
themes and places for a date and the week ahead, by grouping photographs on
their day and month and ignoring the year. With hub data it had two visible
problems. The map was always empty, because the hub has no list of place
coordinates. And the forecast always opened on 3 August.

## What changed

- **A working map.** A new script, `scripts/make_place_gazetteer.py`, matches
  the 7,038 distinct place names in the AI metadata against GeoNames' table of
  every place with more than 1,000 inhabitants. It checks that a matched town
  lies in the county the name gives, so Hockley, Essex isn't placed in
  Birmingham. Landmarks such as Hyde Park or Olympia are placed at the town
  they're in. 10,282 of the 20,444 forecastable photographs can now be mapped,
  and places that share a point, such as everything placed at London, form one
  marker that lists them. The result is a file in the repository,
  `site/assets/place_gazetteer_auto.json`. A curated `place_gazetteer` added
  to the hub would take precedence over it.
- **From a place to its photographs.** Clicking a dot on the map opens a
  list of every photograph at that place for the day, with links to each
  catalogue entry and full-size image. Clicking a name in "Top forecast
  locations" opens the same list beneath it.
- **Any date, as a link.** The forecast opens on today's date. The date, the
  selected day of the week, the chosen theme and the map style are kept in the
  web address, and "Copy link" copies it.
- **Example photographs per theme.** Clicking a theme card lists that day's
  photographs in the theme, 12 at a time with "Show more". Images load only
  when asked, as the museum's thumbnail of the front of the print.
- **Editable theme rules.** "Theme rules" shows the keywords behind each theme,
  with the number of photographs each theme holds. They can be edited and
  applied in the page; re-sorting all 20,444 photographs takes about 0.4
  seconds. The rules export as a `category_map` table (CSV or JSON). Added to
  the hub as a lookup, that table gives everyone the same themes. Reading the
  export back in gives exactly the same themes, which I checked for every
  photograph.

## Bugs checked and fixed

1. The map was always empty, because there were no coordinates. Fixed by the
   generated gazetteer.
2. The forecast opened on 3 August 2026, whatever the date. It now opens on
   today.
3. Date ranges such as "1934-01-01/1934-12-31" were read as 1 January, which
   inflated that day from 43 photographs to 70. Ranges are now left out.
4. 5,004 AI dates where the day and month could be swapped
   ("1962-12-02 / 1962-02-12") weren't flagged. They are now counted under
   "Date caution".
5. A catalogue range such as "1930-1935-10-01" was read as 1 October 1935.
   Fixed, as in the Date Explorer.
6. The 11 photographs dated 29 February never appeared in years without one.
   They now appear with 28 February, with a note.
7. 34 photographs with a day and month but no year ("XXXX-07-23") were left
   out, although this tool ignores the year. They are now included.
8. 1,009 records were left out without explanation. The status line now gives
   the reasons: 453 with a year only, 395 with a month and year only, 125 dated
   by a range, 36 unreadable.
9. Themes misfired. In a sample of 50 photographs, 11 had the wrong theme or
   none:
   - "Industry, Agriculture, …" folders went to Industry;
   - "post war" counted as Military;
   - "King Penguins" and "Queen's Park" counted as Royalty;
   - dogs, bees, Christmas and funerals matched nothing.

   The archive folder now decides more sensibly, and phrases like these are
   ignored. Photographs with no theme fell from 2,290 to 1,062, and
   Agriculture rose from 460 to 2,006. In a second sample of 50, three were
   wrong (a "Royal Veterinary College" and two animal or vegetable folders),
   and these are fixed too.
10. Sorting the photographs into themes took 3.3 seconds, because it built
    over 100 search patterns for every photograph. It now builds them once and
    takes about 1 second.
11. The status line was pale text on a pale background and couldn't be read.
    It now sits on a dark band. Long theme names such as "ENTERTAINMENT" were
    also cut off in the headline. Fixed.
12. "Top forecast locations" ranked "England" as a place. Country- and
    region-only names are no longer counted.
13. The map background showed only "API KEY REQUIRED" tiles. CARTO, which
    supplied the background, now needs a free key, and its watermarked tiles
    load without an error, so the page's switch to OpenStreetMap never
    happened. OpenStreetMap is now the default; a CARTO key can be added in
    the page's settings to bring back the lighter style.
14. Weeks across the year end (28 December to 3 January): checked, correct.
    No bug.
15. The "Reload Data Hub data" button and phone-width layout: checked, both
    fine. No bug.

## Next

Textual Analysis.
