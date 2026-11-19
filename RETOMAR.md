# Placar Perffec — Corrida da Meta (web)

## O que é
Página para o grupo comercial da Perffec, feita para PRINT da tela do notebook: tudo numa linha só,
pizza da meta do time (fatia por vendedor) + uma pizza por vendedor contra a própria meta. Pedida pelo Diego em 16/11/2026, no lugar da imagem JPG.
- **URL:** https://placar-perffec.vercel.app (pública, sem chave, `noindex`). QR: `qr-placar-perffec.png`.
- Só vai o total por pessoa (`dados.json`); nenhum nome de cliente.

## Atualizar
`python atualizar.py` → puxa o mês no WeSales, grava `dados.json` e publica na Vercel (mesmo link).
`--sem-deploy` só grava. Os números NÃO se atualizam sozinhos: é foto do momento em que rodou.
Metas e regra de quem vendeu vêm de `Perffec/Claude/WeSales/gerar_meta_consultores.py` (`METAS_VIGENCIA`); mudar lá.

## Decisões
- **Diego fora do placar SEMPRE** (16/11/2026): só os vendedores, hoje Paulo e Ana (a Thaynara saiu em 19/11/2026);
  meta do time = soma das metas deles (nov/2026: 350 mil). `ORDEM` em `atualizar.py` e `COR` em `index.html`. Vendedor novo = entrar nos dois.
- Cor fixa por pessoa (Paulo azul, Thaynara laranja, Ana verde-água), cinza = o que falta.
- Cards por pessoa ordenados por % da própria meta. A Gamificação (Placar do Método) proíbe ranking;
  este placar de vendas foi pedido explicitamente pelo Diego. São coisas separadas.

## O que falta
- Nada. Atualização só quando o Diego pedir (decidido em 16/11/2026): rodar `python atualizar.py`.
