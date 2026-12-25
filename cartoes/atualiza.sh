#!/usr/bin/env bash
# Baixa os cartões do perfil. Se um serviço falhar, o último cartão bom continua valendo.
cd "$(dirname "$0")" || exit 1
C='bg_color=0d1210&title_color=34d399&icon_color=34d399&text_color=dbe5e0&border_color=26302c&border_radius=10'
R='https://github-readme-stats.vercel.app/api'
baixa() {
  for t in 1 2 3 4; do
    if curl -sfL -m 20 -o "$1.tmp" "$2" && grep -q '</svg>' "$1.tmp" && ! grep -qiE 'something went wrong|could not fetch|rate limit|no description provided' "$1.tmp"; then
      mv "$1.tmp" "$1.svg"; echo "ok $1"; return
    fi
    sleep $((t * 3))
  done
  rm -f "$1.tmp"; echo "mantido $1"
}
baixa linguagens "$R/top-langs/?username=GWCodesDev&layout=compact&langs_count=4&locale=pt-br&card_width=400&$C" &
baixa sequencia 'https://streak-stats.demolab.com/?user=GWCodesDev&locale=pt_BR&card_width=810&border_radius=10&background=0d1210&ring=34d399&fire=34d399&currStreakLabel=34d399&sideLabels=dbe5e0&currStreakNum=eef5f1&sideNums=eef5f1&dates=b9c5bf&stroke=26302c&border=26302c' &
for r in Nexus-erp Portfolio taskflow-api Projeto-Previsao-Tempo; do
  baixa "$r" "$R/pin/?username=GWCodesDev&repo=$r&description_lines_count=2&$C" &
done
(python3 numeros.py || echo "mantido numeros") &
wait
