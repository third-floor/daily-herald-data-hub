---
title: Textual Analysis: comparing, phrases, stamps and the language of the prints over time
date: 2026-12-22
tags: widgets, text analysis, stamps
summary: Textual Analysis gains six tools for reading the corpus. Two subsets can be compared, recurring phrases are listed, and stamps are catalogued with their years in use. Search in context, word associations and word trends are stronger. Stamp formulae no longer swamp the word counts. Fifteen things were checked and thirteen bugs fixed.
---
The Textual Analysis tool reads the text on the backs of the prints: rubber
stamps, typed labels, handwritten notes and accession numbers, plus the AI
activity descriptions. That is about 105,000 texts and 1.2 million words
across 20,136 records. It could count words and show them in context, but
it couldn't say whether a difference between two parts of the archive
mattered. And its counts were dominated by stamp wording: the seven most
common words were *copyright, photograph, daily, herald, number, quoted,
ordering*.

## What changed

- **Compare.** Pick two parts of the archive, such as a decade, a
  photographer or a text type, against another or against everything else.
  The tool lists the words significantly more typical of each, ranked by
  log-likelihood, with a log ratio for the size of the difference and the
  number of records each word is spread across. Clicking a word shows its
  passages in that part of the archive.
- **Phrases.** Recurring two- to four-word sequences, with how many records
  they appear in, the text type they mostly come from and their years.
- **Stamps & formulae.** Texts that recur word for word, numbers aside: 435
  of them, making up 61% of all the texts on the backs. For each, the tool
  gives its variant forms, its years in use, a chart by decade, examples,
  and the undated photographs that carry it. Where a stamp was only used
  for a few years, it suggests a date range for those photographs.
- **Search in context.** It now handles phrases ("quoted when ordering"
  found nothing before; it now finds 8,652 matches) and wildcards
  (`evacu*`). It lists every form matched, can sort by the word before or
  after, shows 200 lines at a time, links to each catalogue entry, and
  exports to CSV.
- **Word associations.** Ranked by log-Dice or mutual information instead of
  raw counts, within 1–5 words, and only counting partners found in several
  different records.
- **Language over time.** Words or phrases per 10,000 words, by year or
  decade, so periods with more surviving text don't look busier. Years with
  too little text are left as gaps, peaks are listed, and clicking a point
  opens those passages.
- **Counting settings.** A new bar lets you:
  - leave out illegible text;
  - leave out stamp formulae, including their wording inside longer texts;
  - leave out numbers;
  - edit the list of words never counted.

## What it already shows

- **Photographers' name stamps** give each staff photographer's years in use:
  Woodbine and Jarché 1932–35, Tomlin 1932–39, Malindine 1933–39, Saidman
  1937–42, Roper 1937–45. That is a dating aid for the 88–98 undated
  photographs carrying each of the most common ones.
- **The 1940s against the rest:** *illus*, *Calcraft*, *Esten*, *Greaves*
  (new names in the credits), *squatters*, *war*, *tribunal*, *troops*,
  *wartime*. Other decades lean to *queen*, *fashion*, *duke* and *match*.
- **Malindine against Tomlin:** Malindine's captions lean to racing and
  sport (*Epsom*, *Ascot*, *the Oval*, *race*, *motor*) and Aldershot.
  Tomlin's lean to politics and football (*conference*, *Labour*, *party*,
  *Fulham*).
- **Word trends:** *evacu…* peaks in 1940 at twelve times its average, and
  *coronation* peaks in 1937 and 1952.

## Bugs checked and fixed

1. **Stamp wording swamped the word counts.** Fixed by the formula settings:
   the top words are now *shows, news, London, Mr, work*.
2. **Numbers counted as words.** Fragments of accession numbers ("19835236",
   "ec4") and bare numbers filled the frequency list. They are now left out
   by default.
3. **Accented letters were dropped.** "Jarché" became "jarch", so the name
   was counted twice, as *jarche* (1,849) and *jarch* (655). Accents are now
   removed before counting.
4. **Transcription markers counted as words.** "[illegible]" was the 15th
   most common word (3,444 times). Markers are now dropped.
5. **Non-years on the charts.** "XXXX", "YYYY", "null", "19XX", "10" and
   blank appeared as years. Only real years are used now.
6. **Chart.js warnings.** The charts asked Chart.js for a tick at every
   whole number, up to 3,096 ticks, which raised warnings. Fixed.
7. **Phrase search found nothing.** Fixed; see Search in context above.
8. **Search in context drew every match at once.** "London" produced 4,685
   rows. It now shows 200 at a time.
9. **Word associations used raw counts.** Common words always won, and a
   rare word gave an empty chart with no message. Both are fixed.
10. **Records loaded full-size images straight away.** Opening a record
    loaded two full-size images from the museum. Images now load only on
    "Show images", as thumbnails.
11. **Some text was read as HTML.** 42 records contain `<` or `>` in their
    text, which was inserted into the page as HTML. It is now escaped.
12. **Some words corrupted the counts.** Words that are also built-in
    JavaScript names, such as "constructor", could corrupt counts or stop an
    analysis. Found while building Compare, and fixed throughout.
13. **Slow to load, and the wrong name.** Preparing the analysis took 4.6
    seconds, because it compared every photographer with every text. It now
    takes about 2.5 seconds, and the page opens in about 4 seconds instead
    of 6. The load screen also called the tool "Photograph Archive
    Explorer"; it now says "Textual Analysis".
14. **Phone layout.** The header and settings didn't fit, and the Typology
    tab was wider than the screen. Fixed.
15. **Search speed.** About 30 milliseconds per search, even for common
    words. No bug.

## Next

Places, round two: protecting the hand-made coordinates and linking the
Place Map with the Explorer.
