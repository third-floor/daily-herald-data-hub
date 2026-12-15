---
title: How the AI Transcription Dashboard works
date: 2026-12-15
tags: widgets, data pipeline, hub
summary: Exploring how the AI Transcription Dashboard supports historical research, reveals patterns in archival data and helps researchers evaluate AI-generated transcriptions and metadata.
---

Following yesterday's exploration of the Transcription Search, today's developer diary looks at another resource within the Daily Herald Data Hub: the [AI Transcription Dashboard](https://third-floor.github.io/daily-herald-data-hub/tools/data_hub.html). While the search site helps researchers discover individual photographs and their associated text, the dashboard takes a broader view, examining patterns across the processed collection and providing tools for evaluating the quality of AI-generated information.

The material is drawn from an archive of around 3.5 million photographs, contact sheets and glass negatives spanning the *Daily Herald*'s history from 1912 to 1964 and continuing into *The Sun* until the early 1970s (Science Museum Group; Fife).

## Understanding the data

Using artificial intelligence to transcribe and interpret historical documents presents both opportunities and challenges. Although AI allows us to process large quantities of archival material, its outputs are not always accurate or consistent. Handwriting, faded stamps, ambiguous dates and overlapping annotations can all introduce difficulties.

The dashboard is designed to make these issues more visible while also supporting historical research. It brings together several areas of analysis that connect with questions raised in scholarship on the *Daily Herald*:

- **Dates:** Examining the chronological distribution of photographs and comparing existing catalogue dates with those extracted or interpreted by AI. Historians identify several distinct phases in the *Herald*'s history: its 1911–1912 origins as a London print-union strike sheet and radical labour daily (Hyde, 2020); its 1929–1930 commercial partnership with Odhams Press, which doubled the paper's size and lifted circulation from around 250,000–300,000 to 2 million by 1933 (Curran and Seaton, 2003; Fife); and its 1964 relaunch as *The Sun*, before its sale in 1969 (Fife). Many museum catalogue records are marked “Undated”, even when typed captions or rubber stamps on the reverse carry precise dates. Recovering these dates helps researchers investigate how visual coverage shifted across these periods – for example, whether the Odhams relaunch was accompanied by an increase in large-format photographs of working people (Nolan, 2020).
- **Photographers:** Exploring photographic attribution, including the standardisation of photographers' names and press agencies. In print, *Daily Herald* photographs were typically credited only to the paper itself (e.g. “Daily Herald Picture”), leaving staff photographers including James Jarché, Edward Malindine, George Woodbine, Leslie Cardew and Harold Tomlin largely unmentioned on the page (Dally-Fitzsimons, 2024). The archive combines in-house work, including material for sister titles such as *Weekly Illustrated* (later *Illustrated*), with photographs supplied by external agencies such as Keystone Press Agency, Topical Press Agency, Fox Photos and Planet News. Standardising these names helps researchers trace individual photojournalists' careers and investigate the relative contributions of staff photographers and external agencies.
- **People and places:** Investigating who and what appears in the archive, distinguishing between people and locations depicted in photographs and those mentioned in associated text. Scholars have examined who was made visible in the *Herald*'s pages and how: whether working people were consistently shown in their occupational environments (Nolan, 2020); how 1930s rural photography navigated the tension between pastoral conventions and rural labour (Hughes, 2011); and how women were represented across different sections, from equal-pay demonstrations and industrial disputes to the “pretty factory girls” series (Fife). Distinguishing depicted locations from places mentioned in the text, such as London or Manchester editorial addresses, helps researchers investigate geographical and social representation across the collection.
- **Text and legibility:** Exploring different types of written material and the challenges involved in interpreting them. Studying captions alongside darkroom stamps, layout measurements and crayon crop marks sheds light on how photographs were physically edited and prepared for publication (Nolan, 2020). Legibility assessments can also highlight material that may be difficult to transcribe automatically, although they do not in themselves establish the accuracy of a transcription.

Global filters allow researchers to narrow these analyses by criteria such as decade, photographer, source dataset or legibility. This makes it possible to move between broad patterns in the processed collection and more specific historical research questions.

## Evaluating the AI

One of the dashboard's most important functions is the assessment of data quality.

The Catalogue–AI Comparison section allows researchers to investigate differences between existing catalogue information and AI-generated metadata. A discrepancy does not necessarily indicate an AI error: a handwritten caption or publication stamp might contain information absent from the catalogue, or refer to a different event in the photograph's history.

Archival practitioners have noted that, if newly generated metadata is to remain useful beyond a single project, it must be clearly linked to existing institutional catalogue records rather than left isolated in separate spreadsheets (*Communities & Crowds*). Comparing the two sources of information also offers a way to investigate the layered working life of the *Daily Herald* picture library, where prints were cross-filed across biographical, thematic and geographical folders or circulated between London and Manchester offices (Fife; *Communities & Crowds*).

The dashboard also identifies repeated processing instances associated with the same photograph and provides information about the AI model, processing errors and computational usage.

A dedicated Human Review section allows users to record their assessments of individual records. The *Communities & Crowds* project demonstrated the value of human participation through *How Did We Get Here?*, in which volunteers deciphered difficult handwriting, questioned institutional metadata and contributed contextual knowledge (*Communities & Crowds*). Similarly, the Human Review feature provides a way to incorporate human judgement rather than treating AI outputs as definitive. These decisions are currently stored locally within the user's browser rather than in a shared database.

## Behind the scenes

The dashboard is built using HTML, CSS and JavaScript, with the Chart.js library providing interactive data visualisations.

It draws upon two generations of transcription data. The earlier format contains relatively straightforward transcriptions alongside catalogue information, while the more recent structured format separates information into categories such as dates, photographers, text elements, people and locations.

The Data Hub prepares these datasets before publication. When the dashboard opens, it downloads the relevant JSON files and processes them within the visitor's browser. Filtering and visualisation take place locally, without requiring a dedicated analytical server or making new requests to an AI model.

This separation between AI processing and subsequent analysis allows the generated data to be examined independently of the technology that originally produced it.

## Bibliography

- *Communities & Crowds* (Science Museum Group / National Science and Media Museum & Zooniverse). Toolkit and case studies on *How Did We Get Here?* (Belknap et al., 2024). *Science Museum Group Journal*, October 2024.
- Curran, James, and Jean Seaton. *Power Without Responsibility: The Press, Broadcasting and New Media in Britain*. December 2003.
- Dally-Fitzsimons, Olivia Diane. “Beyond the page: cataloguing the *Daily Herald* archive of press photographs.” National Portrait Gallery, 2023 (published 23 April 2024).
- Fife, Kirsty. “‘Any More Picketing and I'll Leave’: Reflections on Researching Women's Protest and Politics in the Daily Herald Archive at the National Science and Media Museum.” *Social History Curators Group Journal*, vol. 42.
- Hughes, Damian. “Rural Labour: Photographic Representation of the English Countryside in the 1930s Socialist Press.” *History of Photography* 35, no. 1 (2011): 59–75.
- Hyde, Tom. “‘These Apish Tricks’: Newspaper Cartooning and the Struggle for the Labour Party, 1900–1914.” *Labour History Review*, 2020.
- Nolan, Michael. “An Egalitarian Gaze: Photographic Representations of Working People in Britain, 1919–1939.” PhD thesis, University of Huddersfield, February 2020.
- Science Museum Group / National Science and Media Museum. *Daily Herald* Archive Object Stories and Catalogue Records.
