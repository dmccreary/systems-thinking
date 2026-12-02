---
title: "Causal Loop Diagram Viewer"
description: "A reusable viewer that renders causal loop diagrams from JSON files, with optional menus for loading example CLDs such as the bank balance loop."
image: sims/cld-viewer/cld-viewer.png
og:image: /sims/cld-viewer/cld-viewer.png
social:
  cards: false
---

# Causal Loop Diagram Viewer

There are two versions of the CLD viewer.  The main full version shows all of the menus
for loading new CLDs from the examples directory.  The main with the menus=false option
only displays a single CLE that is passed in as a URL file=myFile-cld.json parameter.

Note that the default version is menu hidden for easier iframe placement

[Run the CLD Viewer with Full Menus with the Bank Balance Example](main.html?menu=true&file=bank-balance-cld.json)

[Run the CLD Viewer with no menus as used in iframe references](main.html?menu=false&file=bank-balance-cld.json)

<iframe src="main.html?file=bank-balance-cld.json" height=300 scrolling="no"> </iframe>