# TV Guide – kanallister

Dette repository indeholder kategorier, kanalnavne, streamadresser, logoer og EPG-id'er til TV Guide-appen.

## Kategorier

Kategoriernes rækkefølge i `categories.json` er den fælles rækkefølge, som både venstremenuen og kanalernes kategorioverskrifter skal følge i TV-guiden.

- Danske kanaler
- Nyheder
- Sport
- Underholdning
- Reality
- Crime & Cops
- Film
- Dokumentar
- Serier
- Komedie
- Børn
- Livsstil
- Kultur
- Politik
- Religion
- Motor
- Internationale
## Kanalformat

Hver kategori har sin egen `kanaler.txt` og en `logos/`-mappe til lokale logoer.

Én kanal pr. linje:

```text
kanalnavn|stream_url|logo|epg_id
```

Logo-feltet kan være en HTTPS-adresse eller en lokal sti relativt til kategoriens mappe, fx `logos/dr1.svg`.

## Danske sprogkanaler

Den 15. december 2026 blev alle **121 poster** fra iptv-orgs danske sprog-playliste importeret og fordelt efter playlistens `group-title`. Derudover er TV 2 Kosmopol bevaret som en separat manuel post under både **Danske kanaler** og **Nyheder**.

Kilde: [iptv-org – Danish language playlist](https://iptv-org.github.io/iptv/languages/dan.m3u)  
Kildekode/udgivelsesgren: [iptv-org/iptv – gh-pages/languages/dan.m3u](https://github.com/iptv-org/iptv/blob/gh-pages/languages/dan.m3u)

Bemærk, at playlisten er en **dansk-sproget** liste. Den indeholder derfor også udenlandske kanaler med dansk lyd eller distribution. Disse er placeret under **Internationale** og deres relevante indholdskategorier.

## Logoer

- Logo-URL'er fra kildelisten er bevaret.
- Lokale logoer lægges i kategoriens `logos/`-mappe.
- Lokale logo-stier i `kanaler.txt` er relative til kategoriens mappe.
- TV 2 Kosmopols logo bruger en ekstern billed-URL i kanalposterne; det er ikke gemt som et lokalt SVG-logo.

## Streamstatus og rettigheder

Kildelisten er community-vedligeholdt. Nogle streams kan være geografisk blokerede, midlertidigt utilgængelige eller ikke sende hele døgnet. At en URL findes i listen er ikke en garanti for, at den virker på dit TV eller at den er tilgængelig i Danmark. Github generer automatisk en liste med status på alle kanaler i dette projekt. se se status her [status](STATUS.md)


Brug kun streamadresser, som du har ret til at tilgå. Repositoryet indeholder links og metadata; det hoster ikke videostreamene.
