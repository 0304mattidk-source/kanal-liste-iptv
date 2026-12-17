# Kanalformat

Hver kategori har sin egen `kanaler.txt` og en mappe med lokale logoer:

```text
kategorier/<kategori>/
  kanaler.txt
  logos/
    kanal-logo.svg
```

## Syntaks

`kanalnavn|stream_url|logo|epg_id`

- Én kanal pr. linje.
- Linjer der starter med `#` og tomme linjer ignoreres.
- `stream_url` er kanalens HLS/DASH-stream.
- `logo` kan være en fuld HTTPS-URL eller en sti relativt til kategoriens mappe, fx `logos/tv2-kosmopol.svg`.
- `epg_id` er valgfrit. Når det findes, bruges kanalens `tvg-id` fra M3U-kilden.
- Kanalrækkefølgen i filen bestemmer rækkefølgen i TV-guiden.
- Kategoriernes rækkefølge styres af `categories.json`.
- En kanal må gerne stå i flere kategorier.

## Logoer

TV-appen skal hente relative logoer fra samme kategori-mappe på GitHubs raw-indhold. Det gør det muligt at tilføje logoer uden at hoste dem på en ekstern billedserver.

## Kildeimport

Dansk-sprogkanalerne er importeret fra iptv-orgs `languages/dan.m3u`. Importen bevarer stream-URL, `tvg-logo` og `tvg-id`, men fjerner tekniske opløsnings-/statusmærker fra de viste kanalnavne.

## Synlighed

Skriv `#always` på en linje lige under kanalen for altid at vise den i TV Guide.
Tagget gælder den foregående kanal i denne kategori. Eksempel:

```text
Min kanal|https://example.org/live.m3u8||MinKanal.dk
#always
```

GitHub Actions opdaterer STATUS.md og status.json hver sjette time. Appen skjuler
kanaler efter tre på hinanden følgende 404/410. Geoblokering kan skjules i
Indstillinger. Uklare fejl, timeout og afvist adgang alene skjuler aldrig kanaler.

Musik importeres fra https://dearbulut.github.io/iptv/?country=us&category=music&online=1
via landets API. Kun online HTTPS-streams med afkodet lyd og billede tilføjes.
Danske fejlmeldinger med succesrate under 80 % udelukker import. Manglende danske
målinger betyder, at tilgængelighed i Danmark ikke er bekræftet. Eksisterende
poster og tags bevares. Kør manuelt under Actions → Kanalkontrol og musik.
