# Kanalformat

Hver kategori har sin egen `kanaler.txt`.

Syntaks:
`kanalnavn|stream_url|logo_url|epg_id`

Eksempel (kun formatdemonstration – ikke en reel kanal):
`Eksempel TV|https://example.invalid/live.m3u8|https://example.invalid/logo.png|eksempel.tv`

- Én kanal pr. linje.
- Linjer der starter med `#` og tomme linjer ignoreres.
- `epg_id` er valgfrit.
- Kanalrækkefølgen i filen er den rækkefølge, kanalerne vises i kategorien.
- Kategoriernes rækkefølge styres af `categories.json`.
