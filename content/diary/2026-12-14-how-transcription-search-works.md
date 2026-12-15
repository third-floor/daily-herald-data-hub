---
title: How the Transcription Search works
date: 2026-12-14
tags: hub, data pipeline, performance, GitHub
summary: A look at how the Transcription Search supports historical research into the Daily Herald archive, from recovering uncredited labour and editorial context to preparing searchable records in the browser.
---

For this first developer diary, I wanted to take a closer look at the [Transcription Search](https://third-floor.github.io/dahlia-daily-transcriptions/), one of the resources linked from the Daily Herald Data Hub. Its purpose is to make the written information associated with the archive's press photographs easier to discover, explore and verify, without requiring visitors to work directly with the underlying datasets.

## More than a photograph

A press photograph can tell us a great deal about the past, but the writing associated with it offers another layer of historical evidence. The *Daily Herald* archive comprises 3.5 million photographs, contact sheets and glass negatives dating from 1912 to 1964 (Science Museum Group). Photographs often carry editorial markings on the front, alongside captions, rubber stamps and handwritten notes on the back. Making this material searchable helps address questions that historians and archival researchers have raised about the collection:

- **Recovering uncredited labour:** In print, *Daily Herald* photographs were usually credited only to the newspaper itself (e.g. "Daily Herald Picture"), leaving staff photographers such as James Jarché, Edward Malindine, George Woodbine, Leslie Cardew and Harold Tomlin largely unmentioned on the page (Dally-Fitzsimons, 2024). Researchers know even less about the people who worked behind the scenes to develop, edit and organise the millions of images (Science Museum Group). Searching stamps and annotations can uncover both photographers' names and the administrative traces of the newsroom.
- **Tracing what made it to print:** Only a proportion of the more than three million photographs taken for the paper were ever published (Dally-Fitzsimons, 2024). Comparing handwritten captions with `USED` date stamps, layout measurements and publication marks helps researchers investigate how images moved from assignment to the printed page, including their potential use in sister publications such as *Weekly Illustrated* (later *Illustrated*) (Hughes, 2011).
- **Connecting images to editorial framing:** Scholars have noted that removing archival photographs from their administrative and editorial context obscures how writers, editors and picture-library staff framed their subjects (Fife). The *Herald* navigated ongoing tensions between its socialist, Labour-aligned mission and commercial pressures. These became particularly significant after Odhams Press formed a partnership with the paper in 1929, ending exclusive Labour movement control and launching a more commercial venture (Richards, 1992/1993; Beers, 2009; Nolan, 2020). Reading original captions alongside the archive's subject classifications allows researchers to investigate how topics such as rural labour, protest and women's work were framed for readers (Hughes, 2011; Fife).

The site brings photographs and their transcriptions together in individual record cards. Where available, these include dates, photographer names, catalogue identifiers and links to original collection records. Expandable sections provide additional information about people, places, rights and editorial details. Visitors can compare the transcribed text with the digitised material rather than having to take the transcription at face value.

## How the search works

The search is designed to be straightforward. Entering a name, place or phrase filters the collection, with matching text highlighted in the results. Searches ignore differences in capitalisation, and a whole-word option allows for more precise matching. For instance, searching for “York” as a whole word avoids matching “Yorkshire”.

These search options support different kinds of historical inquiry:

- **Attribution and newsroom networks:** Searching for a photographer's surname (such as `Jarché` or `Malindine`) or a press agency (such as `Keystone` or `Topical Press`) can help trace individual careers and the broader commercial networks that supplied news images.
- **Themes and representation:** Searching across captions and classifications allows researchers to explore how working people and women were represented in different areas of news coverage. Examples might include comparing sunny, pastoral harvest scenes with coverage of rural protests and tithe disputes (Hughes, 2011), or exploring the *Daily Herald*'s "pretty factory girls" series alongside its coverage of equal-pay campaigns (Fife).

By default, the search concentrates on information presented in the record cards. There are also options to search additional metadata, such as the archive's original filing categories, and rationales, which contain explanatory information associated with the records.

Keeping these options separate helps distinguish matches found in the readily visible information from those found elsewhere in the data. Searching additional metadata also allows researchers to explore the original filing and classification system used by workers in the *Herald*'s picture library (Science Museum Group; Fife).

The search itself is text-based, rather than an AI system interpreting a question or generating an answer. Its value lies partly in the ability to inspect the evidence behind each result.

## Behind the scenes

The website is built using HTML, CSS and JavaScript. Instead of relying on a dedicated search server, it downloads ten JSON data files and prepares the records within the visitor's browser. JSON is a format for storing information in a structured, machine-readable way.

One complication is that the records do not all follow the same structure. The code recognises different versions of the data format and converts them into a common structure. It also attempts to repair certain text-encoding problems that can leave punctuation or accented characters looking garbled – an important detail when searching for names such as *Jarché* or foreign place names.

Preparing a large collection can be demanding on a browser. To reduce interruptions, the site uses a Web Worker, which handles much of this preparation separately from the page interface. Records are returned in batches, allowing the gallery to begin appearing before the preparation process is complete. When the worker is unavailable, a fallback mechanism processes records in smaller batches.

## Next

A useful next step would be to continue improving search clarity, loading behaviour and the ease with which individual records can be verified. The aim is to keep the historical material – and the questions researchers bring to it – at the centre of the experience, with the technology supporting rather than obscuring it.

The [source code is available on GitHub](https://github.com/third-floor/dahlia-daily-transcriptions), and the site includes a schema reference explaining how the underlying information is organised.

## Bibliography

- Beers, Laura. "Education or Manipulation? Labour, Democracy, and the Popular Press in Interwar Britain." *Journal of British Studies* 48, no. 1 (January 2009): 129–152.
- Dally-Fitzsimons, Olivia Diane. "Beyond the page: cataloguing the *Daily Herald* archive of press photographs." National Portrait Gallery, 2023 (published 23 April 2024).
- Fife, Kirsty. "'Any More Picketing and I'll Leave': Reflections on Researching Women's Protest and Politics in the Daily Herald Archive at the National Science and Media Museum." *Social History Curators Group Journal*, vol. 42.
- Hughes, Damian. "Rural Labour: Photographic Representation of the English Countryside in the 1930s Socialist Press." *History of Photography* 35, no. 1 (2011): 59–75.
- Nolan, Michael. "An Egalitarian Gaze: Photographic Representations of Working People in Britain, 1919–1939." PhD thesis, University of Huddersfield, February 2020.
- Richards, Huw George. "Constriction, Conformity and Control: The Taming of the *Daily Herald* 1921–30." PhD thesis, The Open University, 1992/1993.
- Science Museum Group / National Science and Media Museum. *Daily Herald* Archive Object Stories (including "The Daily Herald and Rent Strikes in Britain," 7 October 2021).
