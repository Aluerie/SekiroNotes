# 🏯 SekiroNotes

Personal Sekiro knowledge base: boss guides, mechanics, challenge-run tips and a bank of great runs. It's written in [Obsidian](https://obsidian.md) and published as a website with [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## 🗂️ Layout

| Path | What |
|---|---|
| `docs/` | The Obsidian vault and the website content |
| `docs/.obsidian/snippets/sekiro.css` | Shared styles: link colours, highlights, table tints |
| `docs/assets/attachments/` | Screenshots (Obsidian pastes go here) |
| `docs/assets/doc/` | Images imported from the Google Doc |
| `docs/assets/clips/` | Short video clips |
| `docs/**/.nav.yml` | Page order in the website navigation |
| `docs/_drafts/` | Work in progress, not published |
| `docs/_templates/` | Obsidian templates, not published |
| `mkdocs.yml` | Website settings: theme, colours, plugins |
| `website/hooks/obsidian.py` | Converts Obsidian syntax for the website |
| `website/hooks/redirects.py` | Redirects pages that moved to another site (`extra.moved` in `mkdocs.yml`) |
| `website/overrides/` | Theme override that draws page banners |
| `website/import_gdoc/` | One-off Google Docs importer |
| `private/` | Personal files, not committed (the Google Docs export) |
| `TODO.md` | Open tasks for this repo |

## 🧭 Related repos

| Repo | What |
|---|---|
| [SekiroBossAI](https://github.com/Aluerie/SekiroBossAI) | How each boss's AI picks its moves, read from the game files, on [its own website](https://aluerie.github.io/SekiroBossAI/). Each guide here links to its boss's page there |
| [SekiroClips](https://github.com/Aluerie/SekiroClips) | The boss move clips on SekiroBossAI's chart cards |
| [SekiroRouting](https://github.com/Aluerie/SekiroRouting) | Fastest no-hit boss routes, with LiveSplit splits and autosplits |
| [LiveSplit.AutoHitCounter](https://github.com/Aluerie/LiveSplit.AutoHitCounter) | Hits per split in LiveSplit, from AutoHitCounter |

## 📝 Writing in Obsidian

1. Install Obsidian: `winget install Obsidian.Obsidian`
2. **Open folder as vault** and pick `docs/`.
3. Settings → Community plugins → turn on community plugins, then install:
   - **Supercharged Links**: in its settings, add `type` under *Target Attributes for styled links*. This colours boss and mechanic links.
   - **Image Converter** (optional): converts pasted screenshots to WebP.
   - **Pixel Banner** (optional): shows the `banner:` cover image at the top of notes, like the website does.
4. Settings → Core plugins → enable **Templates**. The template folder is already set to `_templates`.

See `docs/Meta/Formatting Cheatsheet.md` for all supported formatting.

## 👀 Local preview

```sh
uv sync
uv run mkdocs serve
```

Then open <http://127.0.0.1:8000>. The page reloads on every save, and drafts are visible here.

## 📥 Importing from Google Docs

`website/import_gdoc/import_gdoc.py` converts the Google Docs .docx export into the vault. It keeps text colours, coloured table cells and highlights, splits the doc into pages following its tabs, and converts images to WebP.

```sh
uv sync --group gdoc   # also needs ffmpeg on PATH
uv run website/import_gdoc/import_gdoc.py "private/export.docx"
```

> [!warning]
> Re-running it **overwrites** every imported page. Once you edit notes in Obsidian, the vault is the source of truth.

## 🚀 Publishing

Every push to `main` builds and deploys the site to GitHub Pages via `.github/workflows/deploy.yml`.

One-time setup: create the GitHub repo, push, and set the repo's **Settings → Pages → Source** to **GitHub Actions**.
