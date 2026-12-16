---
title: How the Photograph Archive Explorer works
date: 2026-12-16
tags: widgets, data pipeline, hub
summary: Exploring how the Photograph Archive Explorer connects individual photographic records with wider networks of people, places and subjects, opening new possibilities for historical research.
---

Following the previous two entries on the Transcription Search and AI Transcription Dashboard, today's developer diary explores the [Photograph Archive Explorer](https://third-floor.github.io/daily-herald-data-hub/tools/data_vis_explorer.html). While the earlier tools focus on discovering transcribed material and analysing patterns across the collection, the Explorer provides a way of investigating relationships between photographs and the people, places, organisations and subjects associated with them.

## Exploring the archive

The Explorer is organised around two complementary views: a catalogue browser and an interactive entity network.

The Catalogue view allows researchers to search the processed collection and filter photographs by subject. Selecting an individual record brings together its catalogue information, associated images, transcribed text, photographic attribution and editorial metadata.

In the original *Daily Herald* picture library, which grew to roughly 3.5 million photographs spanning 1912 to 1964 and continuing into the early 1970s, prints were filed into biographical, thematic and geographical sections so editors could quickly locate images for a story (Belknap et al., 2024; Fife). Presenting these subject classifications alongside the digitised prints allows researchers to investigate how the filing system shaped the organisation and representation of particular subjects. One example is the classification of women workers under dedicated subdivisions such as 'workers – women – Daily Herald "pretty factory girls"', rather than within general industry folders (Fife).

Different types of written material, including handwritten annotations, rubber stamps and typed captions, are presented separately. These layers can offer evidence of different stages in a photograph's editorial life. Typed labels may preserve assignment captions, rubber stamps can record copyright, `USED` publication dates or circulation between London and Manchester offices, and handwritten annotations may contain layout measurements, crop marks or cross-filing instructions. An equal-pay photograph, for example, might be marked for filing under both 'Equal Pay' and 'Mrs Pankhurst'. Where available, researchers can also examine information about publication history, including reuse in sister titles such as *Weekly Illustrated* (later *Illustrated*) and *John Bull*, alongside copyright and associated people or places (Hughes, 2011).

A connections panel provides another way of navigating the collection, moving beyond the individual photograph towards other records through shared entities. Much like the Community Catalog developed through the *Communities & Crowds* project, which brought institutional metadata and participant-generated tags together on a single page per photograph, this feature turns individual prints into entry points for wider archival exploration (Belknap et al., 2024).

## From photographs to networks

The Entity Network view represents information from the archive as an interactive diagram. Rather than displaying photographs in chronological or catalogue order, it organises their associated entities into a network.

These entities are divided into six categories:

- **Photographers**
- **People depicted**
- **People and organisations mentioned**
- **Places depicted**
- **Places mentioned**
- **Subject terms**

Each entity is represented by a node (a point in the diagram), with connections formed when entities occur within the same photographic record. Larger nodes represent entities associated with more photographs, while adjustable filters allow researchers to concentrate on particular categories or recurring associations.

Selecting a node reveals the photographs associated with it, alongside available AI confidence scores, explanations and references to the original transcribed material. This creates opportunities to investigate relationships that might otherwise remain difficult to identify through conventional catalogue searches.

## Potential research applications

The network offers several possibilities for addressing questions raised in *Daily Herald* scholarship:

- **Photographic specialisation and editorial policy:** Examining connections between photographers and subject terms can help investigate whether individual staff photojournalists, such as James Jarché, Edward Malindine, Harold Tomlin, George Woodbine, Leslie Cardew, Reg Sayers or George W. Roper, or external agencies such as Fox Photos, Topical Press and Planet News, specialised in particular areas of coverage. Identifying individual contributions is especially valuable because published photographs were often credited to the newspaper rather than to the photographer (Dally-Fitzsimons, 2024). Nolan (2020) notes the difficulty of interpreting editorial policy: Jarché's own account emphasises quick wits and chance, yet the archive reveals a persistent interest in photographing working people. Mapping connections between photographers and subjects could help investigate how widely that interest was shared across the newsroom.

- **Representational patterns across areas of coverage:** Exploring subject terms alongside people and organisations can help trace how particular groups were represented. Examples include comparing photographs of rural labour and agricultural protests, such as the Tithe War, with pastoral harvest imagery (Hughes, 2011), or examining how women's political activism, including equal-pay marches, factory strikes and women's liberation demonstrations, sits alongside fashion and human-interest features (Fife).

- **Subject geography and production geography:** Comparing **Places depicted** with **Places mentioned** helps distinguish the geographical subjects of photographs from the administrative geography of newspaper production and distribution. References to industrial towns, rural farms or London protest routes can be examined alongside addresses associated with the newspaper's offices, notably its Fleet Street headquarters in London and its northern office at 2 Chester Street, Oxford Road, Manchester, to which duplicate prints were dispatched.

These connections must, however, be interpreted carefully. Two people associated with the same photograph did not necessarily meet, just as a location mentioned in a caption or office stamp does not necessarily correspond to where the photograph was taken. The network represents associations within archival records rather than verified historical relationships.

Variations in names, uncertain AI identifications and uneven coverage of the archive can also influence the resulting networks. The number of connections should therefore be understood in relation to the processed dataset, rather than as a direct measure of historical significance. The network is best used as a starting point for further investigation of the original records.

## Behind the scenes

The Explorer is built using HTML, CSS and JavaScript, with the network drawn using the browser's Canvas interface. A force-directed layout uses simulated attraction and repulsion to arrange the nodes, helping make clusters of connected entities easier to explore. Their positions reflect the structure of the network rather than physical distance or historical importance.

The Data Hub automatically prepares the structured metadata in a compact JSON format. The Explorer downloads these records through the hub's shared data loader and constructs the network within the visitor's browser.

Images are loaded individually when requested, reducing unnecessary downloads. The original option to upload a separate dataset also remains available.

## Bibliography

- Belknap, Geoffrey, et al. *Communities & Crowds* Toolkit and Case Studies on *How Did We Get Here?*. *Science Museum Group Journal*, October 2024. [https://journal.sciencemuseum.ac.uk/article/communities-and-crowds/](https://journal.sciencemuseum.ac.uk/article/communities-and-crowds/)
- Dally-Fitzsimons, Olivia Diane. "Beyond the page: cataloguing the *Daily Herald* archive of press photographs." National Portrait Gallery, 2023 (published 23 April 2024). [https://www.npg.org.uk/blog/blog-container/beyond-the-page-cataloguing-daily-herald-press-photos](https://www.npg.org.uk/blog/blog-container/beyond-the-page-cataloguing-daily-herald-press-photos)
- Fife, Kirsty. "'Any More Picketing and I'll Leave': Reflections on Researching Women's Protest and Politics in the Daily Herald Archive at the National Science and Media Museum." *Social History Curators Group Journal*, vol. 42. [https://shcg.org.uk/resource/volume-42/](https://shcg.org.uk/resource/volume-42/)
- Hughes, Damian. "Rural Labour: Photographic Representation of the English Countryside in the 1930s Socialist Press." *History of Photography* 35, no. 1 (2011): 59–75. [https://doi.org/10.1080/03087298.2010.511486](https://doi.org/10.1080/03087298.2010.511486)
- Nolan, Michael. "An Egalitarian Gaze: Photographic Representations of Working People in Britain, 1919–1939." PhD thesis, University of Huddersfield, February 2020. [https://ethos.bl.uk/concern/thesis_or_dissertations/822149](https://ethos.bl.uk/concern/thesis_or_dissertations/822149)
