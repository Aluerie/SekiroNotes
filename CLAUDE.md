# 🏯 SekiroNotes

Obsidian vault in `docs/`, published with Material for MkDocs. `website/hooks/obsidian.py` translates Obsidian syntax for the website. Content was imported from a Google Doc with `website/import_gdoc/import_gdoc.py`; the vault is now the source of truth, so don't re-run the importer over edited notes.

## ✍️ Writing conventions

- Only use syntax that renders in both Obsidian and MkDocs: wikilinks, `![[embeds]]`, `> [!callouts]`, `==highlight==` or `<mark>`, `%% comments %%`, inline `<span class="...">`, HTML tables. Don't use MkDocs-only syntax (`!!!` admonitions, `===` content tabs).
- Pages can have frontmatter `type:` (`boss`, `miniboss`, `mechanic`, `item`), which drives link colour and icon.
- Pages in a section share that section's cover as `banner: "[[doc-imageN.webp]]"` plus `banner_y:` (crop position in %). New pages should copy them from a sibling page.
- Open tasks are tracked in `TODO.md`.
- The author's emoji prefixes carry meaning (🪪 boss, ⚔️ combat art, 🍭 consumable, 🪣 skill, 🪚 prosthetic, 🟢 player move, 🖌️/🈲 enemy act, 🎇 kengeki). Keep them.
- Text colour classes: meaning aliases `boss`, `art`, `act`, `kengeki`, `consumable`, `skill`, `prosthetic`, `move`, `status`; colour names `c-red`, `c-orange`, … (full list in the CSS). Highlight classes: `perilous`, `safe`, `punish`, `dim`.
- Coloured table cells: `<td style="--bg:#fff2cc">`.
- Headings start with an emoji. Heading links must include it: `[[iFrames#🥐 Mystery]]`.
- Styles live only in `docs/.obsidian/snippets/sekiro.css`, which is published as `assets/sekiro.css`.
- Page order in the navigation comes from `.nav.yml` files; add new pages there.
- Large videos go on YouTube; only short clips go in `docs/assets/clips/`.
- Each boss guide links to its AI page on the SekiroBossAI site with a plain URL under its title: `> [!tip] 🧠 [How his AI picks his moves](https://aluerie.github.io/SekiroBossAI/gyoubu-oniwa-ai/)`. The two vaults can't wikilink each other.

## 🔧 Checking changes

- `NO_MKDOCS_2_WARNING=1 uv run mkdocs build` must finish without warnings. Broken wikilinks and images are reported as warnings.
- Python: `uv run ruff check`, `uv run ruff format --check` and `uv run ty check` must pass (`ty` needs the `gdoc` group: `uv sync --group gdoc`). Dependencies live in `pyproject.toml` (`uv add`, groups `dev` and `gdoc`), locked in `uv.lock`.

## 🧭 Related repos

These used to live here and moved out, with their history, on 2026-12-11:

- **SekiroBossAI** (`D:\CODE\SekiroBossAI`): boss AI extraction (`bossai`), game-file readers (`gamedata`), boss move clips (`clips`) and the AI pages, on their own website. It has its own copy of `sekiro.css` and `obsidian.py`; a fix to shared styles or the hook may apply to both. Old `boss-ai/...` URLs here redirect to it (`extra.moved` in `mkdocs.yml`).
- **SekiroClips** (`D:\CODE\SekiroClips`): the clip media, published from SekiroBossAI.
- **SekiroRouting** (`D:\CODE\SekiroRouting`): route calculator, LiveSplit splits and autosplit flags.
- **LiveSplit.AutoHitCounter** (`D:\CODE\LiveSplit.AutoHitCounter`): AutoHitCounter hits per split in LiveSplit.
