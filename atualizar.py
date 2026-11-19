"""Atualiza o placar da meta: puxa as vendas do mes no WeSales, grava dados.json e publica na Vercel.
Uso: python atualizar.py [AAAA-MM] [--sem-deploy]
Reaproveita Perffec/Claude/WeSales/gerar_meta_consultores.py (coletar + METAS_VIGENCIA).
Vai so o total por pessoa: nenhum nome de cliente sai daqui."""
import calendar, json, subprocess, sys
from datetime import date, datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.home() / "Desktop" / "Perffec" / "Claude" / "WeSales"))
import gerar_meta_consultores as g

args = [a for a in sys.argv[1:] if not a.startswith("--")]
hoje = date.today()
mes = args[0] if args else hoje.strftime("%Y-%m")
ano, m = map(int, mes.split("-"))
dia = hoje.day if (hoje.year, hoje.month) == (ano, m) else calendar.monthrange(ano, m)[1]

vendas, metas = g.coletar(mes), g.metas_do_mes(mes)
# So os vendedores: o Diego fica fora do placar sempre (pedido dele, 16/11/2026), e a meta
# do placar e a soma das metas dos vendedores.
ORDEM = ["Paulo Fernando", "Ana Souza"]  # Thaynara saiu em 19/11/2026  # cor fixa por pessoa
dados = {
    "mes": mes, "dia": dia, "atualizado": datetime.now().strftime("%d/%m %H:%M"),
    "pessoas": [{"nome": n.split()[0], "meta": metas[n],
                 "vendido": round(sum(v for _, v in vendas.get(n, [])), 2),
                 "vendas": len(vendas.get(n, []))} for n in ORDEM],
}
(AQUI / "dados.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(dados, ensure_ascii=False))

if "--sem-deploy" not in sys.argv:
    import os
    env = {**os.environ, "XDG_DATA_HOME": os.path.join(os.environ["APPDATA"], "xdg.data")}
    subprocess.run("npx vercel@latest --prod --yes", cwd=AQUI, shell=True, check=True, env=env)
