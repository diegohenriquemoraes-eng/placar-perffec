"""Rotina de segunda, 8h (GitHub Actions): placar em imagem no grupo "Comercial Perffec" do WhatsApp.
Envia pelo numero da pre-venda (ChatStart, conexao perffecprevenda), que esta no grupo.
Uso: python segunda.py [--para <numero ou jid>] [--sem-enviar]
Mes do placar = mes de ontem: na segunda que cai no dia 1, vai o fechamento do mes anterior.
Imprime so o que nao e segredo (nada de nome de cliente)."""
import calendar
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from placar import montar

AQUI = Path(__file__).resolve().parent
GRUPO = "120363375858768703@g.us"          # Comercial Perffec
CONEXAO = 31710                            # perffecprevenda (19 97122-7795), v2
API = "https://integracao.agendasistemacrm.com.br/api/v1"
REPO_IMG = "diegohenriquemoraes-eng/placar-perffec"  # publico: a imagem precisa de URL aberta
MESES = ("janeiro fevereiro março abril maio junho julho agosto "
         "setembro outubro novembro dezembro").split()


def k(v):
    return f"R$ {v / 1000:,.0f} mil".replace(",", ".") if v >= 1000 else f"R$ {v:,.0f}".replace(",", ".")


def chrome():
    for c in ("google-chrome", "chromium", "chromium-browser",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe"):
        achado = shutil.which(c) or (c if Path(c).exists() else None)
        if achado:
            return achado
    raise SystemExit("Chrome nao encontrado")


class Calado(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def fotografar(dados, saida):
    with tempfile.TemporaryDirectory() as d:
        for f in ("index.html", "manifest.webmanifest", "apple-touch-icon.png"):
            shutil.copy(AQUI / f, d)
        Path(d, "dados.json").write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
        srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(Calado, directory=d))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{srv.server_address[1]}/"
        perfil = tempfile.mkdtemp()
        subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-sandbox",
                        f"--user-data-dir={perfil}", "--force-device-scale-factor=1.5",
                        "--window-size=1400,820", "--virtual-time-budget=5000",
                        f"--screenshot={saida}", url], check=True, capture_output=True, timeout=120)
        srv.shutdown()
    if not Path(saida).exists():
        raise SystemExit("imagem nao gerada")


def enviar(para, url, legenda):
    chave = os.environ.get("CHATSTART_API_KEY") or Path(
        os.environ["APPDATA"], "perffec-segredos", "chatstart-api-key.txt").read_text(encoding="utf-8-sig").strip()
    corpo = {"id_whatsapp": CONEXAO, "number": para, "url": url, "mediatype": "image",
             "caption": legenda, "skip_intervencao": True}
    req = urllib.request.Request(API + "/whatsapp/mensagem/midia", data=json.dumps(corpo).encode(),
                                 method="POST", headers={"X-API-Key": chave, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            resp = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        resp = {"http": e.code, "corpo": e.read().decode()[:300]}
    ok = resp.get("status") == "success"
    print("envio:", "ok" if ok else resp)
    if not ok:
        raise SystemExit(1)


def legenda_de(dados, agora):
    ano, m = map(int, dados["mes"].split("-"))
    meta = sum(p["meta"] for p in dados["pessoas"])
    tot = sum(p["vendido"] for p in dados["pessoas"])
    mes = MESES[m - 1]
    if (agora.year, agora.month) != (ano, m):
        return f"🏁 Fechamento de {mes}: o time vendeu {k(tot)} de {k(meta)} ({tot / meta:.0%})."
    if tot >= meta:
        return f"🏆 Meta de {mes} batida: {k(tot)} de {k(meta)}!"
    dias = calendar.monthrange(ano, m)[1] - dados["dia"]
    return (f"🔥 Corrida da meta de {mes}: o time está em {k(tot)} de {k(meta)} ({tot / meta:.0%}). "
            f"Faltam {k(meta - tot)} em {dias} dias. Boa semana de vendas!")


def main():
    a = sys.argv[1:]
    para = a[a.index("--para") + 1] if "--para" in a else GRUPO
    agora = datetime.now(timezone(timedelta(hours=-3))).replace(tzinfo=None)
    mes = (agora - timedelta(days=1)).strftime("%Y-%m")
    dados = montar(mes, agora.date(), agora)
    legenda = legenda_de(dados, agora)
    print("mes:", mes)
    print("legenda:", legenda)

    nome = f"placar-{agora:%Y-%m-%d-%H%M}.png"
    (AQUI / "imagens").mkdir(exist_ok=True)
    fotografar(dados, AQUI / "imagens" / nome)
    if "--sem-enviar" in a:
        print("imagem:", AQUI / "imagens" / nome)
        return

    # A imagem vai para o repo publico; o ChatStart busca pela URL raw.
    git = ["git", "-c", "user.name=placar-bot", "-c", "user.email=placar-bot@users.noreply.github.com"]
    subprocess.run(git + ["add", f"imagens/{nome}"], cwd=AQUI, check=True)
    subprocess.run(git + ["commit", "-q", "-m", f"placar {agora:%d/%m/%Y %H:%M}"], cwd=AQUI, check=True)
    subprocess.run(git + ["push", "-q"], cwd=AQUI, check=True)
    url = f"https://raw.githubusercontent.com/{REPO_IMG}/main/imagens/{nome}"
    for _ in range(36):
        try:
            if urllib.request.urlopen(url, timeout=20).status == 200:
                break
        except Exception:
            pass
        time.sleep(5)
    enviar(para, url, legenda)


if __name__ == "__main__":
    main()
