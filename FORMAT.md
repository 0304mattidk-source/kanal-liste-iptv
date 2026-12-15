# Kanalformat

Hver kategori har sin egen `kanaler.txt` og en mappe med lokale logoer:

```text
kategorier/<kategori>/
  kanaler.txt
  logos/
    kanal-logo.svg
```

Syntaks for hver kanal:
`kanalnavn|stream_url|logo|epg_id`

- Én kanal pr. linje.
- Linjer der starter med `#` og tomme linjer ignoreres.
- `stream_url` er kanalens HLS/DASH-stream.
- `logo` kan være en fuld HTTPS-URL eller en sti relativt til kategorimappen, fx `logos/tv2-kosmopol.svg`.
- `epg_id` er valgfrit og kan stå tomt.
- Kanalrækkefølgen i filen bestemmer rækkefølgen i TV-guiden.
- Kategoriernes rækkefølge styres af `categories.json`.

Eksempel med URL-logo:
`TV 2 Kosmopol|https://example.invalid/live.m3u8|https://example.invalid/logo.png|`

Eksempel med lokalt logo:
`TV 2 Kosmopol|https://example.invalid/live.m3u8|logos/tv2-kosmopol.svg|`

TV-appen skal hente relative logoer fra samme kategori-mappe på GitHubs raw-indhold. Det gør det muligt at tilføje logoer uden at hoste dem på en ekstern billedserver.
