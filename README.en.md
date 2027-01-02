# 🤖 Humanoids without the Hype

[![Humanoids without the Hype](guia/assets/banner-en.jpg)](https://inematds.github.io/humanoides-sem-propaganda/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You want to know what humanoid robots can actually do today without getting taken in by promotional videos. This free guide groups 12 robots into three categories (for sale, in pilot programs, and announced only), gives a source and date for each, and offers five questions to check any news story about robots. It’s for working people who don’t code. You can read the guide as is, and the Python kit is optional.

## 📖 User guide

Full guide (landing page and walkthrough)  
**https://inematds.github.io/humanoides-sem-propaganda/guia/en/**

- 🎬 Video: [China has put robots to work delivering the news. Is this the end of journalists?](https://www.youtube.com/watch?v=gIc2TlGpjWk) (Short, 2 min 17 s, in Portuguese)
- 🎬 Video: [The Chinese robot that used to dance now trains to plant explosives and commands robot wolves](https://www.youtube.com/watch?v=bDHatKrv1uw) (Short, 2 min 24 s, in Portuguese)
- 🎬 Video: [Europe has joined the humanoid robot race: what changes for you?](https://www.youtube.com/watch?v=pfF44OLPh_c) (1 min 33 s, in Portuguese)
- 🎬 Video: [Europe has joined the humanoid robot race: what changes for you?](https://www.youtube.com/watch?v=o8Lj0jzJRTw) (Short, 39 s, in Portuguese)
- 🎬 Video: [Robots doing construction work: still a simulation, but how many years until it's real?](https://www.youtube.com/watch?v=aTuuMpmTAA0) (1 min 32 s, in Portuguese)
- 🎬 Video: [Robots doing construction work: still a simulation, but how many years until it's real?](https://www.youtube.com/watch?v=oVUiybeOxgs) (Short, 48 s, in Portuguese)
- 🎬 Video: [Robots are already assembling robots in China: what’s true and what’s hype](https://www.youtube.com/watch?v=58dc0uQKfp4) (2 min 13 s, in Portuguese)
- 🎬 Video: [Robots are already assembling robots in China: what’s true?](https://www.youtube.com/watch?v=OE8iu9LZD70) (Short, 45 s, in Portuguese)

## To get started, paste this prompt into your AI assistant (Claude Code or Codex)

```
Read the repository at https://github.com/inematds/humanoides-sem-propaganda (the README, CHECKLIST.md, and kit/robos.json). Explain the three categories (for sale, in pilot programs, and announced only) and the five questions in plain language. Do not install or change anything until I say yes. Once I say yes, download the kit into a folder of mine, run the tests, and show me that they passed. Then, whenever I paste a news story about a humanoid robot, answer the five questions in CHECKLIST.md, quoting the passage from the story that supports each answer. Run "python3 -m kit noticia --respostas ..." with your answers and tell me the verdict (the kit answers in Portuguese). If the story mentions a robot listed in kit/robos.json, compare the story with the source listed there and tell me whether anything has changed. Do not make up numbers. If the story doesn't say, the answer is "no".
```

- **Just want to understand it without installing anything?** Read the [guide](https://inematds.github.io/humanoides-sem-propaganda/guia/en/) and [CHECKLIST.md](CHECKLIST.md) (in Portuguese).
- **Where can I download it?** The kit is this repository, with no installer required. https://github.com/inematds/humanoides-sem-propaganda

## How much it costs

The guide and the kit are free, and reading costs nothing. You only need a Claude Code or Codex subscription if you want AI to check news stories for you: that uses up your plan's limit. The kit doesn't charge for use. Check the price on the official site.

- **🧠 AI:** If you paste in the ready-made prompt, your AI explains the kit, reads the news story, and answers the 5 questions. That uses up your plan's limit.
- **⚙️ Software, no AI:** The Python kit lists the 12 robots, adds up the answers, gives the verdict, and shows the video that's already been checked. It runs on your computer, without using any AI.

## What’s in the kit

This kit helps you check news stories about humanoid robots with 5 questions and see which robots are for sale, in pilot programs, or announced only. Here’s what you get:

**Main components**

- **[List of 12 robots](kit/robos.json)**: lists 12 robots in three groups (for sale, in pilot programs, or announced only), with what each one does, its price when available, and a source and date.
- **[The 5 questions (in Portuguese)](CHECKLIST.md)**: gives you 5 yes-or-no questions to ask about a robot news story and a table that turns your answers into a verdict.
- **[Program that gives you a verdict](kit/__main__.py)**: takes your 5 yes-or-no answers and tells you whether the story gives you enough detail to check its claims, leaving fact-checking to you.
- **[Fact-checks of viral videos and posts](kit/casos.json)**: covers four cases, robots assembling robots (7 claims), robots doing construction work (7 simulated scenes), Europe in the humanoid race (8 claims) and the three generations of Optimus (5 claims), with what the source says. You can also open the fact-check as a web page in your browser.
- **[Ready-made prompt for your AI](README.en.md)**: asks your AI to answer the 5 questions about any news story you paste in and quote the passage that supports each answer.

**Also included**

- **[Playbook (in Portuguese)](PLAYBOOK.md)**: explains how to build a project like this and update the list every month, with a ready-made research prompt for your AI.
- **[20 automated tests](tests/test_kit.py)**: check that each robot has a source and date and that the verdict follows the scoring rules, without checking whether the sources have changed.

---

## Technical setup

**Prerequisites**  
Python 3.8 or later. The kit uses only the standard library. Tested on Linux with Python 3.12 on December 22, 2026.

Run the commands below to try the kit (the kit answers in Portuguese).

```bash
git clone https://github.com/inematds/humanoides-sem-propaganda
cd humanoides-sem-propaganda
python3 -m unittest discover -s tests -t .      # Ran 21 tests ... OK
python3 -m kit robos                            # os 12 robôs por situação
python3 -m kit robos --situacao piloto
python3 -m kit noticia                          # pergunta uma por uma
python3 -m kit noticia --respostas s,n,s,s,n    # EVIDÊNCIA INSUFICIENTE OU PROMESSA
python3 -m kit caso robos-montando-robos        # a viral video with its main claims checked (output in Portuguese)
python3 -m kit caso robos-montando-robos --html caso.html
python3 -m kit caso robos-na-obra               # robots doing construction work: seven simulated scenes (output in Portuguese)
python3 -m kit caso europa-na-corrida           # Europe in the race: what is fact and what is plan (output in Portuguese)
```

| File | Contents |
|---|---|
| `kit/robos.json` | Status, capabilities, price, source, and date for each of the 12 robots |
| `kit/casos.json` | checked viral videos and posts: what they claim, what the source says, link and date |
| `kit/__main__.py` | The command-line interface (`robos`, `noticia`, `caso`) and the rule for determining the verdict |
| `tests/test_kit.py` | 21 tests covering source citations, the three categories, verdicts, and different answer formats |
| `CHECKLIST.md` | The five questions and the verdict table |
| `guia/` | The guide page (PT, `en/`, `es/`) |

The kit uses no AI. If you use the prompt, it runs through your AI subscription. No API is involved.

## The process, start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Research and record sources and dates | Prompt from step 2 of the playbook | 🧠 Session with Nei |
| 2 | Update the list | Edit `kit/robos.json` | 🧠 Session with Nei |
| 3 | Run the tests | `python3 -m unittest discover -s tests -t .` | ⚙️ Script |
| 4 | Build the guide | `novo-guia.py humanoides-sem-propaganda --monta` and `--idiomas` | ⚙️ Script |
| 5 | Check and review | `pronto-para-revisar.py`, `revisor.sh --autor claude` | ⚙️ Script + 🤖 reviewer |
| 6 | Publish | `git push` (GitHub Pages) | 🧠 Session with Nei |

To build from scratch, see [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese).

## Sources

Every robot in `kit/robos.json` and every figure in the guide has a source link and a date. The research was conducted on December 22, 2026. Performance figures almost always come from the manufacturers themselves. The research did not cover Brazilian prices, taxes, or Anatel.

Open and free content from [INEMA.CLUB](https://inema.club).