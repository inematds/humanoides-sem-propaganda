"""Humanoides sem Propaganda — kit de linha de comando (só biblioteca padrão do Python 3).

    python3 -m kit robos [--situacao venda|piloto|anuncio]
    python3 -m kit noticia                      (pergunta uma por uma)
    python3 -m kit noticia --respostas s,n,s,s,n
"""
import argparse
import json
import sys
from pathlib import Path

DADOS = Path(__file__).with_name("robos.json")

SITUACOES = {
    "venda": "À venda (com preço ou sob consulta)",
    "piloto": "Em piloto, trabalhando em cliente",
    "anuncio": "Só anúncio ou promessa",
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


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m kit", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("robos", help="lista conferida de humanoides por situação")
    r.add_argument("--situacao", choices=list(SITUACOES))
    r.set_defaults(f=cmd_robos)
    n = sub.add_parser("noticia", help="as 5 perguntas para conferir uma notícia")
    n.add_argument("--respostas", help="5 respostas s/n separadas por vírgula")
    n.set_defaults(f=cmd_noticia)
    args = ap.parse_args(argv)
    try:
        return args.f(args)
    except ValueError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
