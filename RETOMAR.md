# Placar Perffec — Corrida da Meta

## O que é
Placar da meta do mês dos vendedores da Perffec: pizza do time (fatia por vendedor) + uma pizza por vendedor
contra a própria meta. Pedido pelo Diego em 16/11/2026. Só vai o total por pessoa; nenhum nome de cliente.
- **Página:** https://placar-perffec.vercel.app (pública, sem chave, `noindex`). QR: `qr-placar-perffec.png`.
- **Repo PÚBLICO** `diegohenriquemoraes-eng/placar-perffec` (ramo `main`): público de propósito, porque a imagem
  precisa de URL aberta para o ChatStart buscar. Nada de segredo nem de nome de cliente aqui; logs só com totais.

## Rotina de segunda, 8h (no ar desde 02/12/2026; não depende do notebook)
- GitHub Actions `segunda.yml`: começa às 7h40 de Brasília e espera até as 8h (o agendamento do GitHub atrasa às vezes).
- `segunda.py`: puxa o WeSales → fotografa a página com o Chrome → grava a PNG em `imagens/` e dá push →
  manda a imagem com legenda pelo ChatStart (`/whatsapp/mensagem/midia`) ao grupo **Comercial Perffec**
  (`120363375858768703@g.us`), saindo do **número da pré-venda** (conexão `perffecprevenda`, id 31710, 19 97122-7795),
  que é membro do grupo. Se esse número sair do grupo ou a conexão cair, o envio falha.
- Mês do placar = mês de ontem: a segunda que cai no dia 1 manda o fechamento do mês anterior.
- Teste: Actions › "Placar no grupo" › Run workflow, com um número em "para" (vazio = grupo).
  Testes de 02/12/2026: número do Diego (5519971238679) e o próprio grupo às 16:58 — os dois chegaram.
- Segredos do repo: `GH_PAT` (lê o coletor no perffec-claude), `WESALES_CONFIG_TXT`, `CHATSTART_API_KEY`.

## Atualizar a página à mão
`python atualizar.py` → puxa o mês no WeSales, grava `dados.json` e publica na Vercel (mesmo link).
`--sem-deploy` só grava. A página NÃO se atualiza sozinha (a rotina de segunda só manda a imagem).
Metas e regra de quem vendeu vêm de `Perffec/Claude/WeSales/gerar_meta_consultores.py` (`METAS_VIGENCIA`); mudar lá.
Dez/2026: Paulo 240 mil, Ana 170 mil (time 410 mil).

## Decisões
- **Diego fora do placar SEMPRE** (16/11/2026, reconfirmado em 02/12/2026): só os vendedores, hoje Paulo e Ana;
  meta do time = soma das metas deles. `ORDEM` em `placar.py` e `COR` em `index.html`. Vendedor novo = entrar nos dois.
- Layout (02/12/2026): meta GRANDE no topo de cada cartão (time e vendedor); o círculo enche com as vendas e no centro vai o TOTAL VENDIDO em R$, nunca a %; a % fica pequena embaixo, junto do "faltam". Colunas se ajustam ao número de vendedores.
- Cor fixa por pessoa (Paulo azul, Thaynara laranja, Ana verde-água), cinza = o que falta.
- Cards por pessoa ordenados por % da própria meta. A Gamificação (Placar do Método) proíbe ranking;
  este placar de vendas foi pedido explicitamente pelo Diego. São coisas separadas.

## Armadilhas já pagas
- O login da Vercel no notebook expira em horas: não serve para publicar pela nuvem (por isso a imagem mora no GitHub).
- O ChatStart não lista grupos; o jid do grupo saiu do WhatsApp Web (`WAWebChatCollection`).

## O que falta
- Nada.
