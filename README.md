# TV Guide – kanallister

Dette repository indeholder kanaldata til TV Guide-appen til Samsung Tizen.

## Struktur

Hver mappe under `kategorier/` er en kategori i TV-guiden. Hver kategori har en `kanaler.txt` og en `logos/`-mappe til logoer, der er gemt direkte i repositoryet.

```text
kategorier/
  danske-kanaler/
    kanaler.txt
    logos/
  nyheder/
    kanaler.txt
    logos/
  sport/
    kanaler.txt
    logos/
  underholdning/
    kanaler.txt
    logos/
  film/
    kanaler.txt
    logos/
  dokumentar/
    kanaler.txt
    logos/
  boern/
    kanaler.txt
    logos/
  internationale/
    kanaler.txt
    logos/
```

## Format for kanaler.txt

Én kanal pr. linje:

```text
kanalnavn|stream_url|logo|epg_id
```

Logo-feltet kan indeholde enten en fuld HTTPS-adresse eller en lokal sti relativt til kategorimappen, fx `logos/kanal.svg`. Se [FORMAT.md](FORMAT.md) for detaljer.

## Kategorier

Kategoriernes rækkefølge, visningsnavne og stier er defineret i `categories.json`. TV-guiden beregner automatisk antallet af kanaler ud fra tekstfilerne.

## Direkte links til appen

Eksempel på kanalfil:
`https://raw.githubusercontent.com/0304mattidk-source/kanal-liste-iptv/main/kategorier/danske-kanaler/kanaler.txt`

## Vigtigt

- Brug kun streamadresser, som du har ret til at tilgå og distribuere.
- Repositoryet indeholder kanalmetadata og links; det hoster ikke selve videostreamene.
- Logoer kan gemmes lokalt i kategoriens `logos/`-mappe, så appen ikke behøver en separat ekstern logo-URL.
- Hold streamadresser og logoer opdaterede.
