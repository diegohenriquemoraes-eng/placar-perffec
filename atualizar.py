"""Atualiza o placar da meta: puxa as vendas do mes no WeSales, grava dados.json e publica na Vercel.
Uso: python atualizar.py [AAAA-MM] [--sem-deploy]"""
import json
import os
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

from placar import montar

AQUI = Path(__file__).resolve().parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
hoje = date.today()
mes = args[0] if args else hoje.strftime("%Y-%m")
dados = montar(mes, hoje, datetime.now())
(AQUI / "dados.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(dados, ensure_ascii=False))

if "--sem-deploy" not in sys.argv:
    env = {**os.environ, "XDG_DATA_HOME": os.path.join(os.environ["APPDATA"], "xdg.data")}
    subprocess.run("npx vercel@latest --prod --yes", cwd=AQUI, shell=True, check=True, env=env)
