"""Check primary international manifests, without downloading video segments."""
import concurrent.futures
import json
import os
import re
from pathlib import Path
from urllib.request import build_opener, HTTPRedirectHandler, Request
from xml.etree import ElementTree
from check import hls_labels, public

BASE = 'https://raw.githubusercontent.com/0304mattidk-source/TV-Guide-TizenBrew/countries/'


class PublicRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if public(newurl):
            return super().redirect_request(req, fp, code, msg, headers, newurl)


def labels(body):
    if b'<MPD' not in body[:2048] or b'<!DOCTYPE' in body.upper():
        return hls_labels(body)
    result = set()
    for group in ElementTree.fromstring(body).iterfind('.//{*}AdaptationSet'):
        if (group.get('contentType') == 'text' or
                any(node.get('mimeType', '').startswith('text/') or
                    node.get('codecs', '').startswith(('stpp', 'wvtt'))
                    for node in group.iter())):
            result.add('DASH ' + group.get('lang', ''))
    return sorted(result)


def scan(url):
    try:
        if not url.startswith('https://') or not public(url):
            return None
        with build_opener(PublicRedirects()).open(Request(url), timeout=5) as response:
            first = response.read(64)
            if not first.lstrip().startswith((b'#EXTM3U', b'<')):
                return None
            body = first + response.read(262144)
        if b'<MPD' not in body[:2048] and not body.lstrip().startswith(b'#EXTM3U'):
            return None
        return labels(body)
    except Exception:
        return None


def get(key):
    with build_opener().open(BASE + key + '.json', timeout=20) as response:
        return json.load(response)


def clean(value):
    return re.sub(r'[^\w .()+/-]', '', value)[:90]


def main():
    report = ['# Internationale undertekster', '',
              'Annoncerede spor i kanalernes primære HLS- og DASH-kilder. '
              'TV-kompatibilitet og aktiv tekst er ikke testet. '
              'Manglende fund udelukker ikke undertekster.', '']
    channels = {}
    for code in get('countries'):
        if not re.fullmatch('[a-z]{2}', code):
            continue
        try:
            for row in get(code):
                channels.setdefault(row['stream'], []).append((code.upper(), row['name']))
        except (OSError, ValueError, KeyError):
            report.append('Kunne ikke hente ' + code.upper())
    if not channels:
        raise RuntimeError('Ingen landelister')
    found = set()
    checked = 0
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for url, tracks in zip(channels, pool.map(scan, channels)):
            checked += tracks is not None
            if tracks:
                for country, name in channels[url]:
                    found.add((country, clean(name), clean(', '.join(tracks))))
    report += ['', f'{checked} læsbare af {len(channels)} kilder. {len(found)} fund.', '']
    for country, name, tracks in sorted(found):
        report.append(f'- **{country}** · {name} · {tracks}')
    Path(os.environ['GITHUB_STEP_SUMMARY']).write_text('\n'.join(report) + '\n')
    if not checked:
        raise RuntimeError('Ingen læsbare spillelister')


if __name__ == '__main__':
    main()
