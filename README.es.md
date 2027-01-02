# 🤖 Humanoides sin Propaganda

[![Humanoides sin Propaganda](guia/assets/banner-es.jpg)](https://inematds.github.io/humanoides-sem-propaganda/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quieres saber qué pueden hacer ya los robots humanoides de verdad, sin dejarte llevar por los videos publicitarios. Esta guía gratuita clasifica 12 robots en tres categorías (a la venta, en fase piloto y solo anunciado), cada uno con su fuente y fecha, e incluye las 5 preguntas para verificar cualquier noticia sobre robots. Está pensada para quienes trabajan y no programan. Puedes leerla directamente y, si quieres, usar el kit en Python.

## 📖 Guía de uso

Guía completa con página de presentación e instrucciones paso a paso  
**https://inematds.github.io/humanoides-sem-propaganda/guia/es/**

- 🎬 Video: [China puso robots a dar las noticias. ¿Es el fin de los periodistas?](https://www.youtube.com/watch?v=gIc2TlGpjWk) (Short, 2 min 17 s, en portugués)
- 🎬 Video: [El robot chino que bailaba ahora se entrena para colocar explosivos y comanda robots lobo](https://www.youtube.com/watch?v=bDHatKrv1uw) (Short, 2 min 24 s, en portugués)
- 🎬 Video: [Europa entró en la carrera de los robots humanoides: ¿qué cambia para ti?](https://www.youtube.com/watch?v=pfF44OLPh_c) (1 min 33 s, en portugués)
- 🎬 Video: [Europa entró en la carrera de los robots humanoides: ¿qué cambia para ti?](https://www.youtube.com/watch?v=o8Lj0jzJRTw) (Short, 39 s, en portugués)
- 🎬 Video: [Robots haciendo obras: todavía es simulación, pero ¿en cuántos años será real?](https://www.youtube.com/watch?v=aTuuMpmTAA0) (1 min 32 s, en portugués)
- 🎬 Video: [Robots haciendo obras: todavía es simulación, pero ¿en cuántos años será real?](https://www.youtube.com/watch?v=oVUiybeOxgs) (Short, 48 s, en portugués)
- 🎬 Video: [En China ya hay robots que ensamblan otros robots: qué es verdad y qué se exagera](https://www.youtube.com/watch?v=58dc0uQKfp4) (2 min 13 s, en portugués)
- 🎬 Video: [En China ya hay robots que ensamblan otros robots: ¿qué hay de cierto?](https://www.youtube.com/watch?v=OE8iu9LZD70) (Short, 45 s, en portugués)

## Para empezar, pega este pedido en tu IA (Claude Code o Codex)

```
Lee el repositorio https://github.com/inematds/humanoides-sem-propaganda (el README, el CHECKLIST.md y kit/robos.json). Explícame en lenguaje sencillo las 3 categorías (a la venta, en fase piloto y solo anunciado) y las 5 preguntas. No instales ni cambies nada hasta que te dé el visto bueno. Cuando te lo dé, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Después, cada vez que pegue una noticia sobre un robot humanoide, responde las 5 preguntas de CHECKLIST.md citando el fragmento de la noticia que justifica cada respuesta, ejecuta "python3 -m kit noticia --respostas ..." con tus respuestas y dime el veredicto. Si la noticia menciona un robot que aparece en kit/robos.json, compárala con la fuente que figura allí y dime si algo cambió. No inventes cifras. Si la noticia no lo dice, la respuesta es «no».
```

- **¿Solo quieres entender el tema, sin instalar nada?** Lee la [guía](https://inematds.github.io/humanoides-sem-propaganda/guia/es/) y el [CHECKLIST.md](CHECKLIST.md) (en portugués).
- **¿Dónde lo descargas?** El kit está en esta carpeta y se usa sin instalador. Repositorio en https://github.com/inematds/humanoides-sem-propaganda

## Cuánto cuesta

La guía y el kit son gratuitos, y leer no gasta nada. Solo necesitas una suscripción a Claude Code o a Codex si quieres que la IA verifique noticias por ti: eso gasta el límite de tu plan. El kit no cobra por uso. Consulta el precio en el sitio oficial.

- **🧠 IA:** Si pegas la instrucción ya preparada, tu IA explica el kit, lee la noticia y responde las 5 preguntas. Eso gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** El kit en Python muestra la lista de los 12 robots, suma las respuestas, da el veredicto y muestra el video ya verificado. Se ejecuta en tu computadora, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a verificar noticias sobre robots humanoides con 5 preguntas y a ver cuáles están a la venta, cuáles están en pruebas piloto y cuáles apenas se han anunciado. Para eso, recibes lo siguiente:

**Los materiales principales**

- **[Lista de los 12 robots](kit/robos.json)**: muestra 12 robots en tres grupos (a la venta, en pruebas piloto o apenas anunciados) e indica qué hacen, cuánto cuestan si se conoce el precio, la fuente y la fecha.
- **[Las 5 preguntas (en portugués)](CHECKLIST.md)**: incluye las 5 preguntas de sí o no para revisar una noticia sobre robots y la tabla que convierte las respuestas en un veredicto.
- **[Programa que da el veredicto](kit/__main__.py)**: recibe tus 5 respuestas de sí o no y te dice si la noticia trae la información necesaria para verificarla, sin determinar si es verdadera.
- **[Videos y publicaciones virales ya verificados](kit/casos.json)**: reúne cuatro casos, robots que ensamblan robots (7 afirmaciones), robots haciendo obra (7 escenas de simulación), Europa en la carrera de los humanoides (8 afirmaciones) y las tres generaciones de Optimus (5 afirmaciones), con lo que dice la fuente; también se puede convertir en una página que puedes abrir en el navegador.
- **[Instrucción ya preparada para tu IA](README.es.md)**: le indica a tu IA que responda las 5 preguntas sobre la noticia que pegues y cite el fragmento que justifica cada respuesta.

**Qué más incluye**

- **[Playbook (en portugués)](PLAYBOOK.md)**: explica cómo armar un proyecto como este y actualizar la lista cada mes, con una instrucción ya preparada para que tu IA haga la investigación.
- **[21 pruebas automáticas](tests/test_kit.py)**: comprueban que cada robot tenga fuente y fecha y que el veredicto siga la regla, sin verificar si la fuente cambió.

---

## Instalación técnica

**Requisitos previos.** Python 3.8 o posterior. Solo se usa la biblioteca estándar. Probado en Linux con Python 3.12 el 22/12/2026.

Salida de los comandos (el kit responde en portugués).

```bash
git clone https://github.com/inematds/humanoides-sem-propaganda
cd humanoides-sem-propaganda
python3 -m unittest discover -s tests -t .      # Ran 21 tests ... OK
python3 -m kit robos                            # os 12 robôs por situação
python3 -m kit robos --situacao piloto
python3 -m kit noticia                          # pergunta uma por uma
python3 -m kit noticia --respostas s,n,s,s,n    # EVIDÊNCIA INSUFICIENTE OU PROMESSA
python3 -m kit caso robos-montando-robos        # un video viral con sus afirmaciones principales verificadas (salida en portugués)
python3 -m kit caso robos-montando-robos --html caso.html
python3 -m kit caso robos-na-obra               # robots haciendo obra: siete escenas de simulación (salida en portugués)
python3 -m kit caso europa-na-corrida           # Europa en la carrera: qué es un hecho y qué es un plan (salida en portugués)
```

| Archivo | Contenido |
|---|---|
| `kit/robos.json` | Los 12 robots, su situación, lo que hacen, el precio, la fuente y la fecha |
| `kit/casos.json` | videos virales verificados: lo que dice el video, lo que dice la fuente, enlace y fecha |
| `kit/__main__.py` | La interfaz de línea de comandos (`robos`, `noticia`, `caso`) y la regla para emitir el veredicto |
| `tests/test_kit.py` | 21 pruebas que cubren los datos con fuente, las 3 categorías, el veredicto y distintos formatos de respuesta |
| `CHECKLIST.md` | Las 5 preguntas y la tabla de veredictos |
| `guia/` | La página (PT, `en/`, `es/`) |

El kit funciona sin IA. Si usas el pedido, la IA se ejecuta con tu suscripción, sin usar ninguna API.

## El proceso, de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Investigar con fuente y fecha | Pedido del PLAYBOOK, paso 2 | 🧠 Sesión con Nei |
| 2 | Actualizar la lista | Editar `kit/robos.json` | 🧠 Sesión con Nei |
| 3 | Ejecutar las pruebas | `python3 -m unittest discover -s tests -t .` | ⚙️ Script |
| 4 | Generar la guía | `novo-guia.py humanoides-sem-propaganda --monta` y `--idiomas` | ⚙️ Script |
| 5 | Verificar y revisar | `pronto-para-revisar.py`, `revisor.sh --autor claude` | ⚙️ Script + 🤖 revisor |
| 6 | Publicar | `git push` (GitHub Pages) | 🧠 Sesión con Nei |

Para construirlo desde cero, consulta el [PLAYBOOK.md](PLAYBOOK.md) (en portugués).

## Fuentes

Cada robot en `kit/robos.json` y cada cifra de la guía tienen enlace y fecha. Investigación del 22/12/2026. Las cifras de rendimiento proceden casi siempre del propio fabricante. La investigación dejó fuera los precios en Brasil, los impuestos y Anatel.

Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).