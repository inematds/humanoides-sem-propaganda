"""Humanoides sem Propaganda — kit de linha de comando (só biblioteca padrão do Python 3).

    python3 -m kit robos [--situacao venda|piloto|anuncio]
    python3 -m kit noticia                      (pergunta uma por uma)
    python3 -m kit noticia --respostas s,n,s,s,n
    python3 -m kit caso                         (casos já conferidos)
    python3 -m kit caso robos-montando-robos [--html saida.html]
"""
import argparse
import html
import json
import sys
from pathlib import Path

DADOS = Path(__file__).with_name("robos.json")
CASOS = Path(__file__).with_name("casos.json")

SITUACOES = {
    "venda": "À venda (com preço ou sob consulta)",
    "piloto": "Em piloto, trabalhando em cliente",
    "anuncio": "Só anúncio ou promessa",
}

STATUS = {
    "confirmado": "CONFIRMADO",
    "exagero": "EXAGERO",
    "errado": "ERRADO",
    "previsao": "É PREVISÃO",
    "simulacao": "SIMULAÇÃO",
}

PERGUNTAS = [
    "A notícia diz quem afirmou e em que data?",
    "O que ela conta já aconteceu (não é 'vai', 'planeja', 'até 2027')?",
    "Ela diz quantos robôs, onde e fazendo o quê?",
    "O número foi medido por alguém de fora da empresa que vende o robô?",
    "O robô fez a tarefa sozinho, sem pessoa controlando à distância e fora de demonstração?",
]


def carregar():
    return json.loads(DADOS.read_text(encoding="utf-8"))


def veredito(respostas):
    """respostas: lista de 5 booleanos. Devolve (rótulo, explicação).

    O veredito mede se a notícia traz o que é preciso para conferir, não se ela é verdadeira:
    uma notícia inventada também pode citar empresa, data e número.
    """
    if len(respostas) != len(PERGUNTAS):
        raise ValueError(f"são {len(PERGUNTAS)} respostas, vieram {len(respostas)}")
    faltam = [str(i) for i, r in enumerate(respostas, 1) if not r]
    if not faltam:
        return ("INFORMAÇÕES COMPLETAS",
                "A notícia traz tudo o que é preciso para conferir. Abra a fonte e confira se ela diz o mesmo.")
    lista = ", ".join(faltam)
    if len(faltam) <= 2 and respostas[0] and respostas[1]:
        return ("INFORMAÇÕES PARCIAIS",
                f"Tem fonte, data e algo que já aconteceu, mas falta a pergunta {lista}.")
    if not respostas[1]:
        motivo = "o que ela conta ainda é promessa"
    elif not respostas[0]:
        motivo = "não diz quem afirmou nem quando"
    else:
        motivo = "faltam detalhes demais"
    return ("EVIDÊNCIA INSUFICIENTE OU PROMESSA", f"{motivo.capitalize()} (perguntas sem resposta: {lista}).")


def ler_resposta(txt):
    t = txt.strip().lower()
    if t in ("s", "sim", "y", "yes"):
        return True
    if t in ("n", "nao", "não", "no"):
        return False
    raise ValueError(f"resposta '{txt}': use s ou n")


def cmd_robos(args):
    d = carregar()
    for chave, titulo in SITUACOES.items():
        if args.situacao and args.situacao != chave:
            continue
        lista = [r for r in d["robos"] if r["situacao"] == chave]
        print(f"\n== {titulo}: {len(lista)} ==")
        for r in lista:
            print(f"- {r['nome']} ({r['empresa']}, {r['pais']}): {r['o_que']}")
            print(f"  preço: {r['preco']} · fonte: {r['fonte']} ({r['data']})")
    print(f"\nConferido em {d['conferido_em']}. {d['aviso']}")
    return 0


def cmd_noticia(args):
    if args.respostas:
        respostas = [ler_resposta(x) for x in args.respostas.split(",")]
    else:
        respostas = []
        for i, p in enumerate(PERGUNTAS, 1):
            respostas.append(ler_resposta(input(f"{i}. {p} (s/n) ")))
    rotulo, expl = veredito(respostas)
    for i, (p, r) in enumerate(zip(PERGUNTAS, respostas), 1):
        print(f"{i}. {'sim' if r else 'não'} · {p}")
    print(f"\n{rotulo}: {expl}")
    return 0


def carregar_casos():
    return json.loads(CASOS.read_text(encoding="utf-8"))["casos"]


def achar_caso(id_):
    for c in carregar_casos():
        if c["id"] == id_:
            return c
    raise ValueError(f"caso '{id_}' não existe; rode 'python3 -m kit caso' para ver a lista")


def veredito_caso(c):
    if all(a["status"] == "simulacao" for a in c["alegacoes"]):
        return ("SIMULAÇÃO", "As cenas não aconteceram. Nenhuma das 5 perguntas tem resposta.")
    return veredito([ler_resposta(r) for r in c["respostas"]])


def quem_diz(c, a):
    """Devolve o rótulo da afirmação: mostra (simulação) ou diz (o resto)."""
    return f"O {c.get('origem', 'vídeo')} {'mostra' if a['status'] == 'simulacao' else 'diz'}"


def nome_fonte(f):
    return f"{f['nome']}: {f['url']}" if f["url"] else f["nome"]


def caso_html(c):
    """Página única do caso, sem dependências: alegações, 5 perguntas e veredito."""
    e = html.escape
    rotulo, expl = veredito_caso(c)
    linhas = []
    for a in c["alegacoes"]:
        f = c["fontes"][a["fonte"]]
        nome = f'<a href="{e(f["url"])}">{e(f["nome"])}</a>' if f["url"] else e(f["nome"])
        ap = f'<p class="f"><i>{e(a["aposta"])}</i></p>' if a.get("aposta") else ""
        linhas.append(
            f'<article class="al {a["status"]}"><p class="v">{quem_diz(c, a)}</p><h2>{e(a["video"])}</h2>'
            f'<b class="st">{STATUS[a["status"]]}</b><p class="f">{e(a["fonte_diz"])}</p>{ap}'
            f'<p class="o">{nome}, {e(f["data"])}</p></article>')
    pergs = "".join(
        f'<li class="{"sim" if r == "s" else "nao"}"><b>{"SIM" if r == "s" else "NÃO"}</b>'
        f'<div><strong>{e(p)}</strong><span>{e(q)}</span></div></li>'
        for p, r, q in zip(PERGUNTAS, c["respostas"], c["porques"]))
    hoje = ""
    if c.get("hoje"):
        f = c["fontes"][c["hoje"]["fonte"]]
        hoje = (f'<p class="r"><strong>O que já existe:</strong> {e(c["hoje"]["texto"])} '
                f'(<a href="{e(f["url"])}">{e(f["nome"])}</a>, {e(f["data"])})</p>')
    return f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(c["titulo"])}</title><style>
*{{box-sizing:border-box;margin:0}}body{{background:#0c0c10;color:#e9e9ee;font:18px/1.45 Inter,system-ui,sans-serif;padding:28px 20px}}
main{{max-width:1160px;margin:auto}}h1,h2,b{{font-family:Sora,Inter,system-ui,sans-serif}}h1{{font-size:clamp(30px,5vw,52px);line-height:1.1}}
.r{{margin:14px 0 24px;max-width:70ch}}.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}
.al{{background:#16161e;border:1px solid #272730;border-left:8px solid var(--c);border-radius:14px;padding:20px}}
.confirmado{{--c:#10b981}}.exagero{{--c:#facc15}}.errado{{--c:#ef4444}}.previsao{{--c:#38bdf8}}.simulacao{{--c:#c4c4cf}}
.v,.o{{color:#9a9aa6;font-size:15px}}.al h2{{font-size:24px;line-height:1.2;margin:4px 0 12px}}
.st{{display:inline-block;background:var(--c);color:#0c0c10;padding:4px 12px;border-radius:8px;margin-bottom:10px}}
.o{{margin-top:10px}}a{{color:#facc15}}ol{{list-style:none;padding:0;margin:32px 0 20px;display:grid;gap:10px}}
li{{display:flex;gap:16px;background:#16161e;border:1px solid #272730;border-radius:12px;padding:14px 18px}}
li b{{flex:none;width:64px;font-size:22px}}.sim b{{color:#10b981}}.nao b{{color:#ef4444}}li span{{display:block;color:#b9b9c4}}
.ver{{background:#facc15;color:#1a1206;border-radius:14px;padding:20px}}.ver b{{font-size:26px;line-height:1.2;display:block}}
</style><main><h1>{e(c["titulo"])}</h1><p class="r">{e(c["resumo"])}</p>{hoje}
<section class="g">{"".join(linhas)}</section><ol>{pergs}</ol>
<section class="ver"><b>{e(rotulo)}</b><p>{e(expl)}</p></section></main></html>
"""


def cmd_caso(args):
    if not args.id:
        for c in carregar_casos():
            print(f"- {c['id']}: {c['resumo']}")
        return 0
    c = achar_caso(args.id)
    if args.html:
        Path(args.html).write_text(caso_html(c), encoding="utf-8")
        print(f"gravado: {args.html}")
        return 0
    print(f"{c['titulo']}\n{c['resumo']}\n")
    for a in c["alegacoes"]:
        f = c["fontes"][a["fonte"]]
        print(f"[{STATUS[a['status']]}] {quem_diz(c, a)}: {a['video']}")
        print(f"  A fonte diz: {a['fonte_diz']} ({nome_fonte(f)})")
        if a.get("aposta"):
            print(f"  {a['aposta']}")
    if c.get("hoje"):
        f = c["fontes"][c["hoje"]["fonte"]]
        print(f"\nO que já existe: {c['hoje']['texto']} ({nome_fonte(f)}, {f['data']})")
    print()
    for i, (p, r, q) in enumerate(zip(PERGUNTAS, c["respostas"], c["porques"]), 1):
        print(f"{i}. {'sim' if r == 's' else 'não'} · {p} {q}")
    rotulo, expl = veredito_caso(c)
    print(f"\n{rotulo}: {expl}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m kit", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("robos", help="lista conferida de humanoides por situação")
    r.add_argument("--situacao", choices=list(SITUACOES))
    r.set_defaults(f=cmd_robos)
    n = sub.add_parser("noticia", help="as 5 perguntas para conferir uma notícia")
    n.add_argument("--respostas", help="5 respostas s/n separadas por vírgula")
    n.set_defaults(f=cmd_noticia)
    c = sub.add_parser("caso", help="vídeos e posts virais já conferidos, afirmação por afirmação")
    c.add_argument("id", nargs="?", help="nome do caso; sem ele, mostra a lista")
    c.add_argument("--html", help="grava o caso numa página HTML")
    c.set_defaults(f=cmd_caso)
    args = ap.parse_args(argv)
    try:
        return args.f(args)
    except (ValueError, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
