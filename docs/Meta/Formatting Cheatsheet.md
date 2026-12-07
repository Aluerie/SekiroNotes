# 🎨 Formatting Cheatsheet

Everything here works the same in Obsidian and on the website.

## 🔗 Links

```md
[[Genichiro]]                         link to a page
[[Genichiro|the castle boss]]         custom text
[[iFrames#🥐 Mystery]]                link to a heading
[[#🎬 Media]]                          heading on this page
```

[[Genichiro]] · [[Genichiro|the castle boss]] · [[iFrames#🥐 Mystery]] · [[#🎬 Media]]

Link colour and icon come from the target page's `type:` in its frontmatter:

| `type:` | Looks like |
|---|---|
| `boss` | [[Genichiro]] |
| `miniboss` | [[Chained Ogre]] |
| `mechanic`, `item` | ready to use, no pages yet |

> [!note]
> Inside a table, write `[[Page\|text]]` with a backslash before the `|`.

Links to YouTube, Twitch, Discord, GitHub, Reddit, Google Docs/Sheets/Drive, Bilibili and Fandom get the site's logo automatically, so just paste the link:

```md
[Genichiro no-hit guide](https://www.youtube.com/watch?v=...)
```

## 🖍️ Highlights

```md
==highlighted==
<span class="perilous">Thrust</span>
<span class="safe">Safe to heal</span>
<span class="punish">Punish window</span>
<span class="dim">minor detail</span>
```

==highlighted== · <span class="perilous">Thrust</span> · <span class="safe">Safe to heal</span> · <span class="punish">Punish window</span> · <span class="dim">minor detail</span>

### 🌈 Doc colours

The colours from the Google Doc. Use the meaning or the colour name, both look the same:

| Meaning | Colour name | Looks like |
|---|---|---|
| `boss` | `c-red` | <span class="boss">🪪Genichiro</span> |
| `art` | `c-darkred` | <span class="art">⚔️Ichimonji</span> |
| `act` | `c-orange` | <span class="act">🈲Sweep</span> |
| `kengeki` | `c-magenta` | <span class="kengeki">🎇K1 Kengeki Act</span> |
| `consumable` | `c-purple` | <span class="consumable">🍭Yashariku</span> |
| `skill` | `c-blue` | <span class="skill">🪣Reverse Lightning</span> |
| `prosthetic` | `c-gold` | <span class="prosthetic">🪚Loaded Spears</span> |
| `move` | `c-green` | <span class="move">🟢Deflect</span> |
| `status` | `c-plum` | <span class="status">🟣Terror</span> |
| | `c-pink`, `c-royal`, `c-linkblue`, `c-lightgreen`, `c-grey` | <span class="c-pink">pink</span> <span class="c-royal">royal</span> <span class="c-linkblue">linkblue</span> <span class="c-lightgreen">lightgreen</span> <span class="c-grey">grey</span> |

```md
<span class="boss">🪪Genichiro</span>
```

## 📊 Coloured tables

A row takes the colour of the highlight inside it:

```md
| Move | Answer |
|---|---|
| <span class="perilous">Sweep</span> | Jump |
| <span class="safe">Bow volley</span> | Heal |
| <span class="punish">Whiffed grab</span> | Free hits |
| Combo | Deflect |
```

| Move | Answer |
|---|---|
| <span class="perilous">Sweep</span> | Jump |
| <span class="safe">Bow volley</span> | Heal |
| <span class="punish">Whiffed grab</span> | Free hits |
| Combo | Deflect |

Imported tables are HTML. A coloured cell looks like `<td style="--bg:#fff2cc">`.

## 💬 Callouts

```md
> [!tip] Title
> Always open.

> [!warning]- Title
> Collapsed until clicked (note the `-`).
```

> [!tip] Title
> Always open.

> [!warning]- Title
> Collapsed until clicked.

Types: `note`, `info`, `tip`, `success`, `question`, `warning`, `danger`, `failure`, `bug`, `example`, `quote`.

## 🎬 Media

```md
![[screenshot.webp]]          image (paste with Ctrl+V in Obsidian)
![[screenshot.webp|400]]      image, 400px wide
![[clip.mp4]]                 short looping video clip
![Caption](https://www.youtube.com/watch?v=VIDEO_ID&t=1m30s)   YouTube from 1:30
```

- Screenshots pasted in Obsidian land in `assets/attachments/`.
- Keep clips short (a few MB) in `assets/clips/`. Long videos go on YouTube.

## 🏞️ Page banner

A cover image shown as a wide strip above the page title. `banner_y` moves the crop (0 = top of the image, 100 = bottom):

```yaml
---
banner: "[[doc-image46.webp]]"
banner_y: 30
---
```

## 🙈 Private and draft content

```md
%% A comment: visible in Obsidian, never published. %%
```

- Put unfinished pages in `_drafts/`. They're visible locally but not published.
- New boss page: use the Obsidian **Insert template** command and pick `Boss`.
