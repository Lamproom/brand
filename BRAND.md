# Lamproom Brand Guide

**Lamproom** (`LR-00`) is the suite of Arch + Hyprland bar lamps, Layer-Shell drawers, and companion tools hosted at `github.com/Lamproom`. Every app places one quiet indicator lamp in your bar and opens a matching drawer out of that icon when clicked. `Lamproom/brand` (`LR-13`) holds the canonical marks, pure-path lockups, README headers, social preview cards, color tokens, and self-hosted fonts so all 23 repositories share one visual system.

The aesthetic comes from railway signal lamps and frosted bar pills on a dark Nord workbench: `#15171a` well ground, `#1b1d20` pill housings, `#4c566a` steel bezels, and crisp WCAG-tested signal colors (`#88c0d0` frost, `#a3be8c` go, `#ebcb8b` caution, `#e29980` burn, `#bf616a` / `#ea858e` stop, and `#b48ead` violet).

## Marks and Clear Space

The organization uses the circular **Fresnel Bullseye** emblem (`LR-00`). Each project uses a unified `128x128` dark pill tile (`rx=30`, `#1b1d20` fill, `#4c566a` border) carrying its own silhouette and primary signal color so every app stays recognizable down to `16px-22px`.

| Catalog | Project | Slug | Mark | Role & Lead Signals |
| :--- | :--- | :--- | :--- | :--- |
| `LR-00` | Lamproom | `lamproom` | [marks/lamproom/mark.svg](marks/lamproom/mark.svg) | Fresnel bullseye: frost, amber, and suite pips |
| `LR-01` | Roundhouse | `roundhouse` | [marks/roundhouse/mark.svg](marks/roundhouse/mark.svg) | Turntable: frost tracks and sage go hub |
| `LR-02` | Switchyard | `switchyard` | [marks/switchyard/mark.svg](marks/switchyard/mark.svg) | 3-aspect signal: crimson, amber, and sage |
| `LR-03` | Waybill | `waybill` | [marks/waybill/mark.svg](marks/waybill/mark.svg) | Manifest card: frost line and amber decision |
| `LR-04` | Signal Box (`credential-broker`) | `credential-broker` | [marks/credential-broker/mark.svg](marks/credential-broker/mark.svg) | Grant pie + hardware key: frost and amber |
| `LR-05` | Tablet | `tablet` | [marks/tablet/mark.svg](marks/tablet/mark.svg) | Tunnel portal + token: frost and brass amber |
| `LR-06` | Logbook | `logbook` | [marks/logbook/mark.svg](marks/logbook/mark.svg) | On-air mic: crimson capsule and snow cradle |
| `LR-07` | Layover | `layover` | [marks/layover/mark.svg](marks/layover/mark.svg) | Night moon + lamp: frost crescent and amber |
| `LR-08` | Daypress | `daypress` | [marks/daypress/mark.svg](marks/daypress/mark.svg) | Botanical plate: sage leaf and amber pip |
| `LR-09` | Tender | `tender` | [marks/tender/mark.svg](marks/tender/mark.svg) | Fuel arc + spark: frost, amber, and burn |
| `LR-10` | Timetable | `timetable` | [marks/timetable/mark.svg](marks/timetable/mark.svg) | Platform clock: violet ring and snow hands |
| `LR-11` | Tannoy | `tannoy` | [marks/tannoy/mark.svg](marks/tannoy/mark.svg) | Station horn: frost megaphone and amber waves |
| `LR-12` | Bar Anchor | `bar-anchor` | [marks/bar-anchor/mark.svg](marks/bar-anchor/mark.svg) | Anchored drawer: frost pip and amber arrow |
| `LR-14` | Telegraph | `telegraph` | [marks/telegraph/mark.svg](marks/telegraph/mark.svg) | Telegraph key: frost key under an amber dot-dash-dot |
| `LR-15` | Coupler | `coupler` | [marks/coupler/mark.svg](marks/coupler/mark.svg) | Linked couplings: frost and snow over green charge pips |
| `LR-16` | Points | `points` | [marks/points/mark.svg](marks/points/mark.svg) | Set of points: frost diverging road, steel straight and amber lamp |
| `LR-17` | Lineside | `lineside` | [marks/lineside/mark.svg](marks/lineside/mark.svg) | Viewfinder: frost crop corners, amber lamp and frost rail |
| `LR-18` | Concourse | `concourse` | [marks/concourse/mark.svg](marks/concourse/mark.svg) | Station hall: solid snow roof over three doorways in frost, amber and violet |
| `LR-19` | Gantry | `gantry` | [marks/gantry/mark.svg](marks/gantry/mark.svg) | Signal gantry: snow bridge holding frost, amber and sage signal pods |
| `LR-20` | Depot | `depot` | [marks/depot/mark.svg](marks/depot/mark.svg) | Workbench console: three health lamps, frost prompt chevron and 4-theme rail |
| `LR-21` | Herokit | `herokit` | [marks/herokit/mark.svg](marks/herokit/mark.svg) | Storyboard frame: bar strip, miniature drawer card and amber play triangle |
| `LR-22` | Freight | `freight` | [marks/freight/mark.svg](marks/freight/mark.svg) | Ribbed boxcar: frost sliding door and amber seal pip |
| `LR-23` | Roadbed | `roadbed` | [marks/roadbed/mark.svg](marks/roadbed/mark.svg) | Converging rails under a tiled compositor frame with amber, sage, and frost pips |

Each folder under [marks/](marks) contains:

- `mark.svg`: primary `128x128` color vector mark.
- `mark-mono-light.svg` and `mark-mono-dark.svg`: single-ink transparent `<mask>` cutouts (`#eceeed` and `#2e3440`) for monochrome badges and stamps.
- `avatar-512.png`: `512x512` centered mark on `#15171a` with ~12% outer padding for GitHub circular avatar crops.
- `icon-256.png`, `icon-64.png`, and `favicon.ico`: transparent raster exports (`16px`, `32px`, `48px` inside `.ico`).

Placement rules:
- Keep at least one quarter of the mark's width as clear space on every side.
- Never stretch, tilt, drop-shadow, or substitute `<text>` elements into [lockups/](lockups); every lockup outlines glyphs to `<path>`.
- For `credential-broker`, keep `Credential Broker` as the repository/CLI name and `Signal Box` as the bar lamp/drawer name, noting both on first mention.

## Color Tokens

Tokens live in [tokens/palette.json](tokens/palette.json) and [tokens/palette.css](tokens/palette.css), locked in `scripts/check.py` to match `bar-anchor/src/palette.rs`. Runtime drawer, widget, and scaling rules live in [bar-anchor/docs/DESIGN-LANGUAGE.md](https://github.com/Lamproom/bar-anchor/blob/main/docs/DESIGN-LANGUAGE.md).

| Role | Token | Hex | Contrast / Usage |
| :--- | :--- | :--- | :--- |
| Dark well | `--lr-well` | `#15171a` | Primary dark ground, sunk wells, and avatar matte |
| Dark pill | `--lr-ink` | `#1b1d20` | Mark tile fill and dark button ink |
| Panel surface | `--lr-panel` | `#1e2024` | Drawer surface (`rgba(30, 32, 36, 0.96)`) |
| Rail surface | `--lr-rail` | `#181a1e` | Recessed chrome rail for wide boards, desktop windows, sidebars, and docks |
| Tile surface | `--lr-tile` | `#2a2d32` | Cards, tabs, and raised bars |
| Bezel / border | `--lr-bezel` / `--lr-border` | `#4c566a` / `#41464e` | Mark frames, dividers, and dim lamps |
| Primary text | `--lr-bright` / `--lr-fg` | `#eceeed` / `#c5c8c6` | Headings and readable copy (`>= 4.5:1` on dark) |
| Dim text | `--lr-dim` | `#9ea6b2` | Subtitles, metadata, and key hints (`>= 4.5:1`) |
| Light ground | `--lr-paper` / `--lr-light-panel` | `#eceff4` / `#e5e9f0` | Light README headers and monochrome targets |
| Light ink | `--lr-light-ink` / `--lr-light-ink-muted` | `#2e3440` / `#4c566a` | Headings and subtitles on light backgrounds |
| Frost / accent | `--lr-frost` | `#88c0d0` | Active tunnels, grants, audio, and release badges |
| Go | `--lr-go` | `#a3be8c` | Healthy states, completed stops, and platform badges |
| Caution | `--lr-caution` | `#ebcb8b` | Amber attention lamps, decisions, and pre-1.0 status |
| Burn | `--lr-burn` / `--lr-mark-burn` | `#e29980` / `#d08770` | `#e29980` for WCAG text; `#d08770` for icons/lamps (`Tender`, `Tablet` portal) |
| Stop | `--lr-stop` / `--lr-mark-stop` | `#ea858e` / `#bf616a` | `#ea858e` for WCAG text; `#bf616a` for icons/lamps |
| Violet | `--lr-violet` | `#b48ead` | Timetable ring and MIT license badges |

## Typography

Two self-hosted SIL OFL 1.1 families live in [fonts/](fonts):

- **IBM Plex Sans** (`400`, `400 italic`, `500`, `600`): titles, wordmarks, and UI descriptions.
- **IBM Plex Mono** (`400`): catalog tags (`LR-00` through `LR-23`), repo paths, and telemetry metadata.

Local Arch configs use PragmataPro, which is proprietary and must not be committed to public repos.

## README & Desktop Conventions

- **App READMEs (`LR-01`..`LR-11`, `LR-14`..`LR-22`):** Keep each app's animated `docs/assets/hero.svg` directly below a compact centered `<picture>` wordmark lockup (`lockups/<slug>-{dark,light}.svg`, height `64`) so the animated bar demo stays above the fold.
- **Suite & library READMEs (`.github`, `bar-anchor`, `brand`):** Use full-width `1200x280` `headers/<slug>-{dark,light}.png` `<picture>` banners.
- **Standard `shields.io` badge colors:** CI workflow badge, Release (`88c0d0`), pre-1.0 status (`ebcb8b`), Platforms (`a3be8c`), and MIT License (`b48ead`).
- **Package & Desktop `.desktop` icons:** Install `marks/<slug>/mark.svg` to `/usr/share/icons/hicolor/scalable/apps/lamproom-<slug>.svg` alongside `icon-256.png` / `icon-64.png`, and `favicon.ico` for Windows/tray builds.

## Rebuilding and Checking

```sh
make build   # regenerate marks/, lockups/, headers/, and social/
make check   # validate SVGs, zero <text> tags, PNG sizes, contrast, links, and bar-anchor parity
```
