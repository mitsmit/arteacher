# Art Teacher: learn to paint by looking

A painting tutor for new painters. It is not colour by numbers. It helps you understand the fundamentals of the painting process, such as value, colour, edges, composition and light, by studying how master painters used them, and then helps you improve your own paintings.

How it works:

1. **Study.** Pick a painting by Turner, Monet, Van Gogh, Constable or any artist you search for, and look at it through lenses that each show one fundamental on the painting itself.
2. **Practise the process.** Follow the Start here steps the way a teacher would walk you through a master study: choose your paints, make a value scale, block in big shapes, mix each colour, refine edges.
3. **Improve your own work.** Upload your own painting for a critique of values, focal point, colour harmony and edges, with tips and named artists to study.

## Run it

No install needed. Either:

- Open `index.html` in Chrome, Edge, Safari or Firefox, or
- Serve the folder: `npx serve .` (or `python3 -m http.server`), then open the address it prints.

The paintings load from Wikimedia Commons, so you need an internet connection.

## Publish on GitHub Pages

In your repo, go to Settings, then Pages, choose "Deploy from a branch", pick `main` and `/ (root)`, and save. The app will be live at `https://<your-user>.github.io/<repo>/`.

## What's inside

| Path | What it is |
| --- | --- |
| `index.html` | The full app in one file (built from `src/`) |
| `src/app.html` | Page layout, styles, image analysis and interaction code |
| `src/data.js` | The 8 paintings, the lens lessons and the Paint it guides |
| `artists.json` | Artist library: saved search results the app uses before going online |
| `tools/build.py` | Rebuilds `index.html` after you edit `src/` |
| `value-converter.html` | Stand-alone value converter (grayscale, value steps, notan) |
| `docs/plan.md` | Short version of the product plan |

To add or edit a painting, change `src/data.js`, then run `python3 tools/build.py`.

### Updating the artist library

Every artist search is saved in your browser, so searching the same artist again needs no internet lookup. To share those saved artists with everyone, press "Export library (artists.json)" under the search box, replace `artists.json` in the repo with the downloaded file, and run `python3 tools/build.py` (this bakes it into `index.html`; on GitHub Pages the app also reads `artists.json` directly). The library ships with Vermeer, Turner, Monet, Van Gogh and Constable, 30 paintings each.

## Features

- Art critic: upload your own painting with "Critique my painting". A measured scorecard (value contrast, value pattern, focal point, colour harmony, colour temperature, edges) gives a 1 to 5 score, a finding and a tip for each, with "Show me" to see it on your painting. This part works everywhere. On claude.ai, Claude adds a full written critique: scores and suggestions for drawing, composition, values, colour, light, edges, brushwork and mood, plus strengths, top 3 fixes, exercises and named artists to study.
- Artist search: type any artist's name to get 3 random paintings from Wikidata and Wikimedia Commons, with "Show 3 more" and a "Not who you meant?" list. The app checks your saved library first, then the built-in `artists.json`, and only searches online for new artists; "Search online again" refreshes one. Searched paintings get all the measured lessons. Live search needs the standalone file or GitHub Pages, because claude.ai blocks outside requests; there, only library artists work.
- Start here: a 10-step guided walkthrough for recreating the painting (gather your colours, make a value scale, see the big value pattern, read each shape's value, draw the big shapes, block in darks then middles then lights, mind your contrast, mix each shape's colour, edges and accents, step back and compare). Each step changes the view of the painting.
- Lenses: Start here, Overview, Composition, Focal point and eye path, Value, Notan, Palette, Colour temperature, Light and shadow, Edges, Brushwork, Depth, Mood, Technique, History, Paint it
- Analysis views: hard/soft/lost edge overlay; warm/cool temperature map; palette extraction with likely pigment and mixing hint; brushwork close-ups and stroke direction; focal points with numbered eye-path arrows; notan (2 or 3 tones); perspective and depth (estimated horizon, vanishing point, atmospheric fading); historical context (movement, period and why it was painted that way)
- Visual tools: thirds, golden-section and diagonal grids; visual weight map and focal points; 3/5/7/9 value steps and notan with a colour/value split slider; main palette with tap-to-locate; warm/cool and intensity maps; highlight and shadow maps; edge map; 3x loupe and texture map
- Paint it guide per painting: canvas size and whether to start small, surface toning, paint list, ordered steps, region colour mixes, and a tap-to-mix helper. The paint list is built from the painting's colour mixes, so every listed paint is used in at least one mix (each paint shows which mixes use it), and the palette lens suggests pigments only from that list, quoting the painting's own recipe when a colour is close to one. The named mixes were checked against the colours measured in each reproduction, and any main colour that no named mix covers is listed under "More colours measured in this painting" with its own starting mix.
- Upload any painting to get the measured lessons. Artist identification and full written lessons for uploads use Claude, which works when the page runs on claude.ai. Outside claude.ai the measured lessons still work.

## Image credits

All 8 paintings are public domain. Images come from Wikimedia Commons; each painting links to its file page in the app.

## Next steps

See `docs/plan.md`: move to an Expo (React Native) app for web, iOS and Android, add museum data import, and generate lessons with the Claude API.
