# Placar Perffec — Corrida da Meta

## O que é
Placar da meta do mês dos vendedores da Perffec: pizza do time (fatia por vendedor) + uma pizza por vendedor
contra a própria meta. Pedido pelo Diego em 16/11/2026. Só vai o total por pessoa; nenhum nome de cliente.
- **Página:** https://placar-perffec.vercel.app (pública, sem chave, `noindex`). QR: `qr-placar-perffec.png`.
- **Repo PÚBLICO** `diegohenriquemoraes-eng/placar-perffec` (ramo `main`): público de propósito, porque a imagem
  precisa de URL aberta para o ChatStart buscar. Nada de segredo nem de nome de cliente aqui; logs só com totais.

## No grupo: toda segunda 8h e a cada venda nova (no ar desde 02/12/2026; não depende do notebook)
- GitHub Actions `segunda.yml`, script `segunda.py`. Envio pelo ChatStart (`/whatsapp/mensagem/midia`) ao grupo
  **Comercial Perffec** (`120363375858768703@g.us`), saindo do **número da pré-venda** (conexão `perffecprevenda`,
  id 31710, 19 97122-7795), que é membro do grupo. Se esse número sair do grupo ou a conexão cair, o envio falha.
- **Segunda:** começa às 7h40 de Brasília e espera até as 8h. Mês = mês de ontem (segunda dia 1 = fechamento do anterior).
- **Venda nova (vigia):** a cada 15 min, das 7h às 20h45. Compara o vendido de cada vendedor com `estado.json`;
  se subiu, posta a imagem. Venda de madrugada sai às 7h.
- **Só a imagem, sem texto** (pedido do Diego, 02/12/2026): nem na segunda nem na venda nova vai legenda.
  Sem venda nova, só grava `dados.json`/`estado.json`. Venda do Diego não entra (ele está fora do placar).
- A **página** no ar lê `dados.json` direto do GitHub, então se atualiza sozinha com a vigia (cache de até 5 min).
- Teste: Actions › "Placar no grupo" › Run workflow (modo segunda/venda; "para" vazio = grupo) ou `python segunda.py --sem-enviar`.
  **O número do Diego NUNCA recebe o placar** (02/12/2026, `segunda.py` recusa): a Thamiris vê no ChatStart tudo o que o número
  da pré-venda manda. Os testes de 02/12 que foram ao número dele foram apagados da conversa.
- Segredos do repo: `GH_PAT` (lê o coletor no perffec-claude), `WESALES_CONFIG_TXT`, `CHATSTART_API_KEY`.
- A skill `venda-perffec` (passo 6) sabe que o placar posta sozinho: não postar à mão.

## Trava de venda no WeSales (03/12/2026)
- `trava.yml` a cada 5 min (24 h) e um passo antes de cada rodada do placar rodam `perffec-claude/WeSales/trava_venda.py`:
  card do funil Comercial em Vendidos/won que não está em `vendas_liberadas.json` volta para Assinatura de contrato
  (nota no contato + aviso no ntfy, segredo `NTFY_URL`). Por isso venda posta pelo vendedor não chega ao placar.
- E o placar só soma card liberado (`coletar(mes, so_liberadas=True)`): venda sem contrato assinado nunca aparece, nem por um minuto.
- Só o Claude libera: `trava_venda.py liberar <card> <envelope assinado>`. Regra completa no `CLAUDE.md` da Perffec.

## Atualizar a página à mão
`python atualizar.py` → puxa o mês no WeSales, grava `dados.json` e publica na Vercel (mesmo link).
Só é preciso para publicar mudança de layout (`index.html`); os números a página já puxa do GitHub.
Metas e regra de quem vendeu vêm de `Perffec/Claude/WeSales/gerar_meta_consultores.py` (`METAS_VIGENCIA`); mudar lá.
Dez/2026 (Diego, 28/12): Paulo e Vinicius com 150 mil cada (time 300 mil). Vendedor sem meta entra em `SEM_META`: o cartão mostra só o vendido.

## Decisões
- **Diego fora do placar SEMPRE** (16/11/2026, reconfirmado em 02/12/2026): só os vendedores, hoje Paulo e Vinicius (entrou em 28/12/2026; Ana saiu em 15/12);
  meta do time = soma das metas deles. `ORDEM` em `placar.py` e `COR` em `index.html`. Vendedor novo = entrar nos dois.
- **Cartões alinhados (Diego, 28/12/2026):** TIME e vendedores têm a mesma largura e as mesmas medidas; nome, meta, falta e círculo ficam na mesma altura. Todo vendedor mostra as mesmas informações.
- **Layout (04/12/2026, aprovado pelo Diego): identidade da Perffec** — fundo preto `#141414`, verde `#3E7459` (texto `#7fb596`),
  branco, fonte Archivo (`Archivo.ttf`) e o logo `logo-perffec.png` (de `posts-perffec`). Em cada cartão: "META" com o valor ao lado
  e, embaixo, "FALTA" com o valor ao lado (meta batida: "BATEU 🏆 +R$ X"); o círculo enche com as vendas e no centro vai o VENDIDO em R$.
  **Nenhuma porcentagem** no quadro e nada de "Faltam X em N dias" no topo. Colunas se ajustam ao número de vendedores.
  Logo e fonte novos precisam estar na lista de `fotografar` do `segunda.py`.
- O layout azul-escuro com ritmo esperado (não aprovado) ficou no `git stash` deste repo, caso ele queira rever.
- Cor fixa por pessoa (Paulo azul, Thaynara laranja, Ana verde-água), cinza = o que falta.
- Cards por pessoa ordenados por % da própria meta. A Gamificação (Placar do Método) proíbe ranking;
  este placar de vendas foi pedido explicitamente pelo Diego. São coisas separadas.

## Armadilhas já pagas
- **Cron do GitHub não é confiável (04/12/2026):** o `*/15` do placar rodou 1 vez no dia e a trava `*/5` parou às 07h47; a venda da Atelier KC (Ana) só foi ao grupo com Run workflow à mão. Por isso a venda é dada com `trava_venda.py dar <card> <envelope> <valor>`, que dispara este workflow (modo venda) na hora pela API (GH_TOKEN ou `gh`). O cron fica só como rede de segurança.
- O login da Vercel no notebook expira em horas: não serve para publicar pela nuvem (por isso a imagem mora no GitHub).
- O ChatStart não lista grupos; o jid do grupo saiu do WhatsApp Web (`WAWebChatCollection`).

## O que falta
- Nada.
