# As 5 perguntas para conferir uma notícia de robô humanoide

Responda **sim** ou **não** lendo a notícia. Se a notícia não diz, a resposta é **não**.

1. **Quem disse, e em que data?** A notícia diz quem afirmou (empresa, instituto, jornal) e quando?
2. **Já aconteceu ou é promessa?** O que ela conta já aconteceu? ("vai", "planeja", "até 2027" = não)
3. **Quantos robôs, onde, fazendo o quê?** Ela diz o número de robôs, o lugar e a tarefa?
4. **Quem mediu o número?** O número foi medido por alguém de fora da empresa que vende o robô?
5. **O robô fez sozinho?** Fez a tarefa sem pessoa controlando à distância (teleoperação) e fora de demonstração ensaiada?

## Veredito

| Respostas | Veredito |
|---|---|
| 5 sim | **Informações completas** (agora abra a fonte e confira) |
| 3 ou 4 sim, com as perguntas 1 e 2 em sim | **Informações parciais** |
| o resto | **Evidência insuficiente ou promessa** |

O veredito diz se a notícia traz o que é preciso para conferir, não se ela é verdadeira: uma notícia inventada também pode citar empresa, data e número. "Não diz" é diferente de "é falso".

No computador: `python3 -m kit noticia --respostas s,n,s,s,n`
