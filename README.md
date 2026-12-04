# unfrozen-media

Rendered reels and covers for Unfrozen Music (@unfrozen.music), served by GitHub Pages so Instagram, Facebook and YouTube can fetch them for publishing.

- `drafts/<brief_id>/<variant>.mp4` and `.jpg` - variants produced from a brief in the desk.
- `lab/<id>.mp4` and `.jpg` - short experiment clips for Threads posts (not touched by the daily drafts cleanup).
- `test/` - a 5-second check clip used to confirm the platforms accept files from this host.
- `src_img/` - source photographs for the pipeline (fetched by `fetch-commons`). They stay in this repository but are not part of the published site (`.github/workflows/pages.yml`).

Published at https://sangre-de-drago.github.io/unfrozen-media/

## Keeping the site small

GitHub aborts a Pages deployment after 10 minutes. At 5-6 GB the site no longer fit (27.11 and 01.12.2026), so:

- the site is built by `.github/workflows/pages.yml` without `src_img/` and `tools/`;
- a folder of `drafts/` leaves the site once every reel in it is out and nothing reads it any more. Kept until then: drafts on the release plan or not yet published, and the reels other work is cut from (`appad1127` - the app ad behind every ending card; `boro1114/B2` - the 73 reels; `bmw0wfukt`, `sun1126` - hooks of the app ad; `caco1125` - the Caco story; `chandbaori1128/V1` - the voiced versions).

Removed folders stay in the history on GitHub. The working clone may be shallow (since 04.12.2026 the cloud copy keeps only the latest commit, without old file contents): first `git fetch origin <commit>` (or `git fetch --unshallow`). A whole folder comes back with `git checkout <commit> -- drafts/<folder>`, one file without touching the tree with `git show <commit>:drafts/<folder>/<file> > <file>`:

| Removed | Folders | Commit that still has them |
|---|---|---|
| 27.11.2026 | dome1106 isf1105 belur1104 ley1030 dc1101 inv1113 cats1029 zica1029 libbell1112 gory1107 stras1110 sand1106 lux1104 bells1112 s4u1030 budapest1106 bmw0x99wi bmvrya1fi | 86a7324 |
| 01.12.2026 | angkor1114 bronze1114 funchal1118 hal1114 kailasa1114 kha1114 lep1114 n731126 n73long1127 piac1119 pram1114 prometheus1118 ross1118 saigon1126 tambdi1114 xpost1129, smmar1119/V1-V3 | 329873c |
