"""Public HTTP streams only. No credentials in the scan job."""
import concurrent.futures as futures
import datetime
import html
import ipaddress
import json
from pathlib import Path
import re
import socket
import subprocess
from urllib.parse import urlsplit
from urllib.request import urlopen
from urllib.error import HTTPError

MUSIC = Path('kategorier/musik/kanaler.txt')
SOURCE = 'https://dearbulut.github.io/iptv/api/v1/by-country/us.json'


def public(url):
    try:
        u = urlsplit(url)
        if u.scheme not in ('http', 'https') or not u.hostname or u.username or u.password:
            return False
        return all(ipaddress.ip_address(x[4][0]).is_global
                   for x in socket.getaddrinfo(u.hostname, u.port or 443))
    except (ValueError, OSError, UnicodeError):
        return False


def classify(message):
    if re.search(r'geo[-_ ]?blocked\b|not available in (your|this) (country|region)|geo.restricted\b|ikke tilgængelig i dit land', message, re.I):
        return 'geo'
    if re.search(r'HTTP error (401|403|451)|Server returned (401|403|451)', message):
        return 'restricted'
    if re.search(r'(HTTP error|Server returned) (404|410)\b', message):
        return 'dead'
    return 'unknown'


def probe(url):
    if not public(url):
        return {'state': 'unknown'}
    try:
        result = subprocess.run([
            'ffprobe', '-v', 'error', '-protocol_whitelist', 'http,https,tcp,tls,crypto',
            '-rw_timeout', '7000000', '-read_intervals', '%+2', '-count_frames',
            '-show_entries', 'stream=codec_type,codec_name,width,height,nb_read_frames',
            '-of', 'json', url], capture_output=True, timeout=24)
        streams = json.loads(result.stdout or b'{}').get('streams', [])
        decoded = [s for s in streams if str(s.get('nb_read_frames', '')).isdigit()
                   and int(s['nb_read_frames']) > 0]
        video = next((s for s in decoded if s['codec_type'] == 'video'), None)
        audio = next((s for s in decoded if s['codec_type'] == 'audio'), None)
        if video and audio and not result.returncode:
            return dict(state='ok', video=str(video.get('height', '?'))+'p '+video.get('codec_name',''),
                        audio=audio.get('codec_name','?'))
        state = classify(result.stderr.decode(errors='replace'))
        if state in ('restricted', 'dead', 'unknown'):
            # FFprobe often omits the HTTP response body explaining a denial.
            try:
                with urlopen(url, timeout=5) as response:
                    body = response.read(4096)
            except HTTPError as exc:
                with exc:
                    body = exc.read(4096)
            if classify(body.decode(errors='ignore')) == 'geo':
                state = 'geo'
        return {'state': state}
    except (subprocess.TimeoutExpired, ValueError, OSError):
        return {'state': 'unknown'}


def candidates(data, urls, ids, names):
    for ch in data:
        if (ch.get('country') != 'US' or 'music' not in (ch.get('categories') or [])
                or ch.get('is_nsfw') or not ch.get('online') or ch.get('availability') != 'online'):
            continue
        dk = (ch.get('regional') or {}).get('DK') or {}
        if dk.get('fail', 0) and dk.get('ratio', 0) < .8:
            continue
        for stream in ch.get('streams', []):
            url = stream.get('url') or ''
            if ((stream.get('health') or {}).get('status') != 'online'
                    or stream.get('referrer') or stream.get('user_agent')
                    or not url.startswith('https://') or stream.get('geo_blocked')):
                continue
            logo = ch.get('logo') or ''
            row = [ch['name'], url, logo if logo.startswith('https://') else '', ch['id']]
            if any(re.search(r'[|\x00-\x1f\r\n]', v) for v in row) or row[0].startswith('#'):
                continue
            if url not in urls and row[3] not in ids and row[0].casefold() not in names:
                yield row


def main():
    rows = []
    for cat in json.loads(Path('categories.json').read_text()):
        for line in Path(cat['path']).read_text().splitlines():
            if line.strip() and not line.lstrip().startswith('#'):
                fields = [x.strip() for x in line.split('|')]
                rows.append((fields + ['']*4)[:4])
    urls, ids, names = {r[1] for r in rows}, {r[3] for r in rows}, {r[0].casefold() for r in rows}
    previous = json.loads(Path('status.json').read_text())
    note = ''
    try:
        with urlopen(SOURCE, timeout=25) as response:
            data = json.load(response)
        if not isinstance(data, list) or not data:
            raise ValueError()
        new = list(candidates(data, urls, ids, names))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        note = 'Musikkilden kunne ikke læses. Eksisterende kanaler er bevaret.'
        new = []
    status = {}
    with futures.ThreadPoolExecutor(8) as pool:
        targets = sorted(urls | {r[1] for r in new})
        for url, result in zip(targets, pool.map(probe, targets)):
            result['failures'] = previous.get(url, {}).get('failures', 0)+1 if result['state']=='dead' else 0
            status[url] = result
    additions = []
    for row in new:
        name, url, _, identifier = row
        if status[url]['state']!='ok' or identifier in ids or name.casefold() in names or url in urls:
            continue
        additions.append('|'.join(row))
        rows.append(row)
        ids.add(identifier)
        names.add(name.casefold())
        urls.add(url)
    if additions:
        MUSIC.write_text(MUSIC.read_text().rstrip()+'\n'+'\n'.join(additions)+'\n')
    Path('status.json').write_text(json.dumps({u:status[u] for u in sorted(urls)}, indent=2)+'\n')
    labels = dict(ok='Lyd og billede', unknown='Usikker', geo='Geoblokeret', restricted='Adgang afvist', dead='404/410')
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    report = ['# Kanalstatus', '', now, '', f'{len(new)} musikstreams vurderet. {len(additions)} tilføjet.', note,
              '', 'Målt fra GitHub. Tilgængelighed i Danmark kan afvige.', '',
              '| Kanal | Resultat | Video | Lyd | 404/410 i træk |','|---|---|---|---|---|']
    for name, url, _, _ in rows:
        item = status[url]
        report.append('| {} | {} | {} | {} | {} |'.format(html.escape(name), labels[item['state']],
                      item.get('video','—'), item.get('audio','—'), item['failures']))
    Path('STATUS.md').write_text('\n'.join(report)+'\n')


if __name__ == '__main__':
    main()
