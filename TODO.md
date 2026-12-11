# 📝 TODO

## 🖼️ Moveset diagrams (draw.io)

The boss guides have a "🚛 Moveset Diagram" row that is empty: the diagrams were not part of the Google Docs export.

- [ ] Export each draw.io diagram as PNG. Prefer **PNG with "Include a copy of my diagram"** enabled (`.drawio.png`): it is a normal image but stays editable in draw.io.
- [ ] Put them in `docs/assets/diagrams/`, named after the boss (e.g. `Genichiro.drawio.png`).
- [ ] Embed each one in its boss page's "Moveset Diagram" row.

## 🏷️ Official names

The game's own names (health bars, `item.msgbnd.dcx` → `NPC名.fmg`; SekiroBossAI's `gamedata/names.py` reads them) differ from the nicknames used across the notes.

- [ ] Decide which pages, titles and links should use the official names, e.g. "Fire Isshin" → Isshin Ashina, "Sword Saint Isshin" → Isshin, the Sword Saint, "Bull" → Blazing Bull.
- [ ] Rename them, keeping the nickname where people search for it, and fix the wikilinks.

## 🤝 CONTRIBUTING.md

Write a solid `CONTRIBUTING.md` so other people can help:

- [ ] Setup: cloning, Obsidian vault and plugins, local preview with `mkdocs serve`.
- [ ] Writing conventions: page frontmatter (`type`, `tags`, `banner`), emoji prefixes, colour classes, links, callouts. Link to the formatting cheatsheet.
- [ ] Media rules: screenshots as WebP, short clips only, long videos on YouTube, credit other people's runs.
- [ ] Workflow: branch, commit style, pull request, what gets reviewed.
- [ ] How to suggest a fix without git (GitHub issue or editing a file in the browser).
