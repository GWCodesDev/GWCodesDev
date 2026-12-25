"""Cartão com estrelas, commits e repositórios, lidos da API do GitHub.
O desenho segue o modelo do github-readme-stats (licença MIT)."""
import json, os, urllib.request
from pathlib import Path

USUARIO = 'GWCodesDev'

def api(caminho):
    cab = {'Accept': 'application/vnd.github+json', 'User-Agent': 'cartoes-do-perfil'}
    if os.environ.get('GITHUB_TOKEN'):
        cab['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    with urllib.request.urlopen(urllib.request.Request('https://api.github.com/' + caminho, headers=cab), timeout=20) as r:
        return json.load(r)

perfil = api(f'users/{USUARIO}')
repos = api(f'users/{USUARIO}/repos?per_page=100')
commits = api(f'search/commits?q=author:{USUARIO}&per_page=1')['total_count']
linhas = [
    ('M8 .25a.75.75 0 01.673.418l1.882 3.815 4.21.612a.75.75 0 01.416 1.279l-3.046 2.97.719 4.192a.75.75 0 01-1.088.791L8 12.347l-3.766 1.98a.75.75 0 01-1.088-.79l.72-4.194L.818 6.374a.75.75 0 01.416-1.28l4.21-.611L7.327.668A.75.75 0 018 .25z', 'Total de estrelas', sum(r['stargazers_count'] for r in repos)),
    ('M1.643 3.143L.427 1.927A.25.25 0 000 2.104V5.75c0 .138.112.25.25.25h3.646a.25.25 0 00.177-.427L2.715 4.215a6.5 6.5 0 11-1.18 4.458.75.75 0 10-1.493.154 8.001 8.001 0 101.6-5.684zM7.75 4a.75.75 0 01.75.75v2.992l2.028.812a.75.75 0 01-.557 1.392l-2.5-1A.75.75 0 017 8.25v-3.5A.75.75 0 017.75 4z', 'Total de commits', commits),
    ('M2 2.5A2.5 2.5 0 014.5 0h8.75a.75.75 0 01.75.75v12.5a.75.75 0 01-.75.75h-2.5a.75.75 0 110-1.5h1.75v-2h-8a1 1 0 00-.714 1.7.75.75 0 01-1.072 1.05A2.495 2.495 0 012 11.5v-9zm10.5-1V9h-8c-.356 0-.694.074-1 .208V2.5a1 1 0 011-1h8z', 'Repositórios públicos', perfil['public_repos']),
]
corpo = ''.join(
    f'<g class="l" style="animation-delay:{300 + i * 150}ms" transform="translate(25 {54 + i * 26})"><path fill="#34d399" d="{d}"/><text x="26" y="13">{nome}</text><text x="350" y="13" text-anchor="end" class="n">{valor}</text></g>'
    for i, (d, nome, valor) in enumerate(linhas))
desc = ', '.join(f'{n}: {v}' for _, n, v in linhas)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="140" viewBox="0 0 400 140" role="img" aria-label="{desc}"><style>text{{font:600 14px 'Segoe UI',Ubuntu,Sans-Serif;fill:#dbe5e0}}.t{{font-size:18px;fill:#34d399}}.n{{font-weight:700;fill:#eef5f1}}.l{{animation:a .4s ease-out both}}@keyframes a{{from{{opacity:0}}to{{opacity:1}}}}@media(prefers-reduced-motion:reduce){{.l{{animation:none}}}}</style><rect x=".5" y=".5" width="399" height="139" rx="10" fill="#0d1210" stroke="#26302c"/><text class="t" x="25" y="34">Estrelas e commits</text>{corpo}</svg>'''
Path(__file__).with_name('numeros.svg').write_text(svg, encoding='utf-8')
print(desc)
