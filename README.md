# 🤖 Humanoides sem Propaganda

[![Humanoides sem Propaganda](guia/assets/banner.jpg)](https://inematds.github.io/humanoides-sem-propaganda/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você quer saber o que os robôs humanoides já fazem de verdade, sem cair em vídeo de propaganda. Este guia gratuito separa 12 robôs em três situações (à venda, em piloto, só anúncio), cada um com fonte e data, e traz as 5 perguntas para conferir qualquer notícia de robô. É para quem trabalha e não programa. Para ler, não precisa de nada; o kit em Python é opcional.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/humanoides-sem-propaganda/guia/**

- 🎬 Vídeo: [A China colocou robôs para dar a notícia. É o fim dos jornalistas?](https://www.youtube.com/watch?v=gIc2TlGpjWk) (Short, 2 min 17 s)
- 🎬 Vídeo: [O robô chinês que dançava agora treina para plantar explosivo e comanda robôs-lobo](https://www.youtube.com/watch?v=bDHatKrv1uw) (Short, 2 min 24 s)
- 🎬 Vídeo: [A Europa entrou na corrida dos robôs humanoides: o que muda para você?](https://www.youtube.com/watch?v=pfF44OLPh_c) (1 min 33 s)
- 🎬 Vídeo: [A Europa entrou na corrida dos robôs humanoides: o que muda para você?](https://www.youtube.com/watch?v=o8Lj0jzJRTw) (Short, 39 s)
- 🎬 Vídeo: [Robôs fazendo obra: ainda é simulação, mas em quantos anos vira real?](https://www.youtube.com/watch?v=aTuuMpmTAA0) (1 min 32 s)
- 🎬 Vídeo: [Robôs fazendo obra: ainda é simulação, mas em quantos anos vira real?](https://www.youtube.com/watch?v=oVUiybeOxgs) (Short, 48 s)
- 🎬 Vídeo: [Robô já monta robô na China: o que é verdade e o que é exagero](https://www.youtube.com/watch?v=58dc0uQKfp4) (2 min 13 s)
- 🎬 Vídeo: [Robô já monta robô na China: o que é verdade?](https://www.youtube.com/watch?v=OE8iu9LZD70) (Short, 45 s)

## Para começar, cole este pedido na sua IA (Claude Code ou Codex)

```
Leia o repositório https://github.com/inematds/humanoides-sem-propaganda (o README, o CHECKLIST.md e o kit/robos.json). Me explique em linguagem simples as 3 situações (à venda, em piloto, só anúncio) e as 5 perguntas. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois, cada vez que eu colar uma notícia sobre robô humanoide, responda às 5 perguntas do CHECKLIST.md citando o trecho da notícia que justifica cada resposta, rode "python3 -m kit noticia --respostas ..." com as suas respostas e me diga o veredito. Se a notícia citar um robô que está no kit/robos.json, compare com a fonte de lá e diga se algo mudou. Não invente número: se a notícia não diz, a resposta é "não".
```

- **Quer só entender, sem instalar?** Leia o [guia](https://inematds.github.io/humanoides-sem-propaganda/guia/) e o [CHECKLIST.md](CHECKLIST.md).
- **Onde baixar?** Não há instalador: o kit é esta pasta. Repositório: https://github.com/inematds/humanoides-sem-propaganda

## Quanto custa

O guia e o kit são gratuitos, e ler não gasta nada. Você só precisa de uma assinatura do Claude Code ou do Codex se quiser que a IA confira notícias por você: isso gasta o limite do seu plano. O kit não cobra por uso. Confira o preço no site oficial.

- **🧠 IA:** Se você colar o pedido pronto, a sua IA explica o kit, lê a notícia e responde às 5 perguntas. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O kit em Python lista os 12 robôs, soma as respostas, dá o veredito e mostra os vídeos já conferidos. Roda no seu computador, sem gastar IA.

## O que vem no kit

Este kit serve para você conferir notícias de robô humanoide com 5 perguntas e ver o que já está à venda, em piloto ou só no anúncio. Para isso, você recebe:

**As peças principais**

- **[Lista dos 12 robôs](kit/robos.json)**: mostra 12 robôs em três grupos (à venda, em piloto, só anúncio), com o que fazem, preço quando há, fonte e data.
- **[As 5 perguntas](CHECKLIST.md)**: traz as 5 perguntas de sim ou não para ler uma notícia de robô e a tabela que transforma as respostas em veredito.
- **[Programa que dá o veredito](kit/__main__.py)**: recebe os seus 5 sim ou não e diz se a notícia traz o que é preciso para conferir; não diz se ela é verdadeira.
- **[Vídeos e posts virais já conferidos](kit/casos.json)**: traz quatro casos, robôs que montam robôs (7 afirmações), robôs fazendo obra (7 cenas de simulação), a Europa na corrida dos humanoides (8 afirmações) e as três gerações do Optimus (5 afirmações), com o que a fonte diz; também vira página para abrir no navegador.
- **[Pedido pronto para a sua IA](README.md)**: orienta a IA a responder às 5 perguntas sobre a notícia que você colar, citando o trecho que justifica cada resposta.

**O que vem junto**

- **[Playbook](PLAYBOOK.md)**: explica como montar um projeto igual e atualizar a lista todo mês, com um pedido de pesquisa pronto para a IA.
- **[21 testes automáticos](tests/test_kit.py)**: confere se cada robô tem fonte e data e se o veredito segue a regra; não verifica se a fonte mudou.

---

## Instalação técnica

**Pré-requisitos:** Python 3.8 ou mais novo, só a biblioteca padrão. Testado em Linux com Python 3.12, em 22/12/2026.

```bash
git clone https://github.com/inematds/humanoides-sem-propaganda
cd humanoides-sem-propaganda
python3 -m unittest discover -s tests -t .      # Ran 21 tests ... OK
python3 -m kit robos                            # os 12 robôs por situação
python3 -m kit robos --situacao piloto
python3 -m kit noticia                          # pergunta uma por uma
python3 -m kit noticia --respostas s,n,s,s,n    # EVIDÊNCIA INSUFICIENTE OU PROMESSA
python3 -m kit caso robos-montando-robos        # um vídeo viral conferido: as principais afirmações
python3 -m kit caso robos-montando-robos --html caso.html
python3 -m kit caso robos-na-obra               # robôs fazendo obra: sete cenas de simulação
python3 -m kit caso europa-na-corrida           # a Europa na corrida: o que é fato e o que é plano
python3 -m kit caso optimus-geracoes            # Optimus, gerações 1, 2 e 3: o que cada vídeo prova
```

| Arquivo | O que tem |
|---|---|
| `kit/robos.json` | os 12 robôs: situação, o que fazem, preço, fonte e data |
| `kit/casos.json` | vídeos e posts virais conferidos: o que dizem, o que a fonte diz, link e data |
| `kit/__main__.py` | a linha de comando (`robos`, `noticia`, `caso`) e a regra do veredito |
| `tests/test_kit.py` | 21 testes: dados com fonte, as 3 situações, veredito, respostas em vários jeitos |
| `CHECKLIST.md` | as 5 perguntas e a tabela do veredito |
| `guia/` | a página (PT, `en/`, `es/`) |

O que gasta IA: nada no kit. A IA só entra se você usar o pedido, pela sua assinatura. Nenhuma API.

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | Pesquisar com fonte e data | pedido do PLAYBOOK, passo 2 | 🧠 sessão com o Nei |
| 2 | Atualizar a lista | editar `kit/robos.json` | 🧠 sessão com o Nei |
| 3 | Testar | `python3 -m unittest discover -s tests -t .` | ⚙️ script |
| 4 | Montar o guia | `novo-guia.py humanoides-sem-propaganda --monta` e `--idiomas` | ⚙️ script |
| 5 | Conferir e revisar | `pronto-para-revisar.py`, `revisor.sh --autor claude` | ⚙️ script + 🤖 revisor |
| 6 | Publicar | `git push` (GitHub Pages) | 🧠 sessão com o Nei |

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md).

## Fontes

Cada robô no `kit/robos.json` e cada número no guia tem link e data. Pesquisa de 22/12/2026. Números de desempenho são, quase sempre, do próprio fabricante. Preço no Brasil, impostos e Anatel não foram pesquisados.

Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club).
