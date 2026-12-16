---
title: Date Explorer: uncertain dates, images on demand and shareable views
date: 2026-12-17
tags: widgets, data quality
summary: The Date Explorer now opens on today's date, shows where each date came from and whether it is uncertain, loads images on request, and can share any view as a link. Eight bugs were checked and seven fixed, including blank charts on the Statistics tab.
---
Today's focus was the Date Explorer, the calendar of when the Daily Herald
photographs were taken or published. Its data comes from 21,453 dated records,
of which 20,443 can now be placed on a calendar day.

## What changed

- **A useful opening view.** The tool opens on today's date in "On this day"
  instead of 1 January 1972, a year with a single photograph. Switching to a
  specific year picks the year with the most photographs on that day.
- **Year at a glance.** A 12 × 31 grid above the calendar shows how many
  photographs exist for every day of the chosen year, or of all years combined.
  Clicking a square opens that day.
- **Where each date comes from.** Every record says whether its date was read
  by the AI from the back of the print or comes from the catalogue, and what the
  date records: photograph taken, caption written, depicted event and so on.
  New filters use this, including "Leave out uncertain dates".
- **Images on demand.** "Show images" loads the museum's thumbnails for one
  record, or for every record of a day. Nothing is downloaded until asked.
- **Shareable views.** The view, date and filters are kept in the address, and
  "Copy link to this view" copies it.

## Bugs checked and fixed

1. It opened on 1972, the latest year, with one photograph. Fixed.
2. Changing the year while on 29 February kept that day in non-leap years
   ("29 February 1937 — 0 images"). Fixed.
3. 5,028 AI dates have two or more readings, mostly because the day and month
   could be either way round (2/12 or 12/2). The first reading was used without
   saying so. Each is now marked, and can be filtered out.
4. Dates that aren't a single day were mishandled. A range such as
   `1934-01-01/1934-12-31` was placed on 1 January, and 33 dates with a day and
   month but no year were dropped. Ranges are now left off, and dates without a
   year appear in "On this day". The page explains why the remaining rows aren't
   on the calendar.
5. At phone width the calendar was cut off after three days of the week. It now
   fits.
6. After loading a different file, every button was handled twice: "Next month"
   jumped two months. Fixed.
7. Dates shifting by a day in other time zones: checked in London, Los Angeles
   and Auckland, no bug.
8. The Statistics tab showed empty boxes instead of charts. The page loaded the
   charting library (Chart.js 4.4.4) from a cdnjs address that apparently
   doesn't exist for that version, so no chart could be drawn. This was already
   in the original file. It now loads the library from jsDelivr, like the other
   tools, and shows a short explanation instead of empty boxes if the library
   ever fails to load. The local tests had hidden this, because they supplied the
   library whatever address the page asked for; they now only accept the exact
   addresses the pages should use.

## Next

The Photograph Archive Explorer.
