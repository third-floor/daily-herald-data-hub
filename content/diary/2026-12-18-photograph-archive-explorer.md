---
title: Photograph Archive Explorer: filters, shareable links, CSV export and a faster catalogue
date: 2026-12-18
tags: widgets, performance
summary: The Photograph Archive Explorer now filters by decade, photographer and place, shares any view as a link, exports the current list as CSV, and responds about twenty times faster. Nine bugs were checked and eight fixed.
---
Today's focus was the Photograph Archive Explorer, the catalogue and entity
network built on the structured (v6) metadata for 20,136 photographs. The tool
had been designed around one export file at a time. With the whole archive
loaded from the hub, it had become slow and some of its panels gave wrong
answers.

## What changed

- **A catalogue that keeps up.** The list now shows 60 photographs at a time,
  with "Show more" for the next 60, instead of putting all 20,136 on the page.
  Selecting a photograph went from about 0.6 seconds to under 0.03, and a search
  for "london" from about half a second to 0.02.
- **New filters.** Decade, photographer and place (depicted or mentioned) can now
  be combined with the search, with type-ahead across every name. There is also
  a filter for whether people or places are named, or there is no date. The old
  subject filter only appears when the data has subject terms.
- **Shareable links.** The selected photograph, search, filters and tab are kept
  in the web address. "Copy link" and "Copy link to this photograph" copy it, so
  a set of results can be sent to someone else.
- **CSV export.** "Export CSV" downloads every photograph in the current list,
  not only the page shown. It includes the people, places, story and the text
  on the back.

## Bugs checked and fixed

1. Clicking a box in the Connections panel did nothing and threw an error,
   because of quotes in the code behind each box. Fixed.
2. An entity's panel said "Unique to this photograph" unless the network tab had
   been opened first, even for London, which appears in thousands of
   photographs. The count is now always right, with a button to list them all.
3. Sidebar thumbnails downloaded the full-size image for a 44-pixel preview.
   They now use the museum's small thumbnails, with the full image one click
   away.
4. Search was accent- and field-sensitive. "montreal" and "montréal" gave
   different results, and the museum uid, rights holders and story titles
   weren't searchable. Fixed.
5. The list rebuilt all 20,136 entries on every click. Fixed by the paged
   catalogue.
6. The entity network ran at about five frames a second, because it compared
   every pair of 6,662 visible entities on every frame. It now starts with the
   ~500 most connected entities and draws a frame in about 0.02 seconds.
7. The network opened off-centre, in the top-left corner, and large networks
   collapsed into one overlapping ball. It now opens centred and fitted, and
   circles push each other apart. The middle of the network is still crowded,
   because most entities share photographs with many others.
8. At phone width, the three columns squeezed the record view to 61 pixels. The
   columns now stack.
9. Records with no date, no text elements or no images: checked, no errors.

## Next

The AI Transcription Dashboard.
