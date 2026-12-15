# TV Guide – kanallister

Dette repository indeholder kanaldata til TV Guide-appen til Samsung Tizen.

## Struktur

Hver mappe under `kategorier/` er en kategori i TV-guiden. Hver mappe indeholder en `kanaler.txt` med kanalernes oplysninger.

```text
kategorier/
  danske-kanaler/kanaler.txt
  nyheder/kanaler.txt
  sport/kanaler.txt
  underholdning/kanaler.txt
  film/kanaler.txt
  dokumentar/kanaler.txt
  boern/kanaler.txt
  internationale/kanaler.txt
```

## Format for kanaler.txt

Én kanal pr. linje:

```text
kanalnavn|stream_url|logo_url|epg_id
```

- `kanalnavn`: Navnet som vises i TV-guiden.
- `stream_url`: Direkte streamadresse, typisk HLS `.m3u8`.
- `logo_url`: Direkte URL til kanalens logo (PNG, SVG eller WebP).
- `epg_id`: Valgfrit kanal-ID, der matcher en XMLTV/EPG-kilde. Kan stå tomt.

Linjer der starter med `#` er kommentarer. Tomme linjer ignoreres. Brug `|` som separator; brug ikke separatoren inde i værdier.

Eksempel på format (ikke en fungerende kanal):
```text
# Kanalnavn|streamadresse|logoadresse|epg-id
Eksempel TV|https://example.invalid/live.m3u8|https://example.invalid/logo.png|eksempel.tv
```

## Kategorier

Kategoriernes rækkefølge og visningsnavne er defineret i `categories.json`. TV-guiden viser kategorierne i denne rækkefølge og kan beregne kanalantallet fra de tilhørende filer.

## Direkte links til appen

Filerne kan hentes direkte fra GitHubs raw-indhold. Eksempel:

`https://raw.githubusercontent.com/0304mattidk-source/kanal-liste-iptv/main/kategorier/danske-kanaler/kanaler.txt`

## Vigtigt

- Brug kun streamadresser, som du har ret til at tilgå og distribuere.
- Repositoryet indeholder kanalmetadata og links; det hoster ikke selve videostreamene.
- Hold streamadresser og logoer opdaterede.
