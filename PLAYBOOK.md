# PLAYBOOK — Humanoides sem Propaganda, da pasta vazia ao guia no ar

## 1. Pastas
```
humanoides-sem-propaganda/
├── kit/robos.json      # a lista conferida (fonte + data em cada robô)
├── kit/casos.json      # vídeos virais conferidos: as principais afirmações
├── kit/__main__.py     # CLI: robos, noticia e caso
├── tests/test_kit.py   # 20 testes
├── CHECKLIST.md        # as 5 perguntas
├── guia/               # landing + guia (PT, en/, es/)
└── ferramentas/gerar-foto.sh
```

## 2. Pesquisa antes de escrever
Uma pesquisa com fonte e data por fato (aqui: `~/projetos/output/hg1/pesquisa-humanoides-2026-12.md`, 22/12/2026).
Regra: item visto só no trecho da busca não entra; anúncio entra como anúncio; número de fabricante é dito como do fabricante.

Prompt para o Claude Code ou o Codex:
> Pesquise o estado dos robôs humanoides hoje. Para cada fato, dê a URL e a data da fonte. Marque [A] o que é anúncio e [T] o que você não abriu. Grave num arquivo .md.

## 3. Kit
- `kit/robos.json`: um item por robô com `situacao` = `venda` | `piloto` | `anuncio`, `fonte` (https) e `data`.
- `kit/__main__.py`: `robos [--situacao]` e `noticia [--respostas s,n,...]` (veredito pela tabela do CHECKLIST).
- Teste: `python3 -m unittest discover -s tests -t .` → `Ran 20 tests ... OK`.

- `kit/casos.json`: cada `alegacoes` leva `video` (o que o vídeo diz), `status` = `confirmado` | `exagero` | `errado` | `previsao` | `simulacao` (este com `aposta`, a nossa opinião); `origem` = `post` quando não é vídeo, `fonte_diz` e `fonte`; `respostas` são as 5 perguntas. `caso <id> [--html arquivo]` mostra ou grava a página.

## 4. Guia
`python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py humanoides-sem-propaganda`, preencher o corpo, `--monta`, `--idiomas`; imagens pelo Codex `image_gen`; `pronto-para-revisar.py` até PRONTO; revisor independente; push.

## 5. Atualizar
A cada mês: reconfira cada `fonte` do `robos.json`, mude `situacao`/`data` e o `conferido_em`, rode os testes e atualize as datas no guia.
