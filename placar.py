"""Monta os dados do placar (so o total por pessoa, nenhum nome de cliente).
Metas e regra de quem vendeu: Perffec/Claude/WeSales/gerar_meta_consultores.py (METAS_VIGENCIA).
A pasta WeSales vem de WESALES_DIR (na nuvem) ou do Desktop (no notebook)."""
import calendar
import contextlib
import io
import os
import sys
from pathlib import Path

sys.path.insert(0, os.environ.get("WESALES_DIR") or str(Path.home() / "Desktop" / "Perffec" / "Claude" / "WeSales"))
import gerar_meta_consultores as g  # noqa: E402

# So os vendedores: o Diego fica fora do placar sempre (pedido dele, 16/11/2026 e 02/12/2026),
# e a meta do placar e a soma das metas dos vendedores. Vendedor novo = entrar aqui e no COR do index.html.
ORDEM = ["Paulo Fernando", "Vinicius Corsi"]  # Thaynara saiu em 19/11/2026; Ana em 15/12/2026; Vinicius entrou em 28/12/2026, ainda sem meta (None)


def montar(mes, hoje, agora):
    ano, m = map(int, mes.split("-"))
    dia = hoje.day if (hoje.year, hoje.month) == (ano, m) else calendar.monthrange(ano, m)[1]
    with contextlib.redirect_stdout(io.StringIO()):  # o coletor pode imprimir cliente: nao vai para log
        vendas = g.coletar(mes, so_liberadas=True)
    metas = g.metas_do_mes(mes)
    return {
        "mes": mes, "dia": dia, "atualizado": agora.strftime("%d/%m %H:%M"),
        "pessoas": [{"nome": n.split()[0], "meta": metas.get(n),
                     "vendido": round(sum(v for _, v in vendas.get(n, [])), 2),
                     "vendas": len(vendas.get(n, []))} for n in ORDEM],
    }
