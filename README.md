# Biogas site screener for methanol units

**An independent proof of concept for Rise, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Rise. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Rise is building compact units that turn biogas from sources like farms, landfills and wastewater plants into methanol, a liquid fuel and chemical that is easy to store and transport.

## The problem I think you face

There are thousands of biogas sources, and most are a poor fit: too small, too dilute, too sour, or the gas is already sold under a power contract. Sales and project teams can waste months on sites that a quick screen would rule out. What's needed early is a rough, honest first pass that ranks sites and says why.

## What this proof of concept does

- Estimates methanol output per site from biogas flow and methane fraction, using textbook chemistry and an assumed efficiency and uptime.
- Flags the usual deal-breakers: low methane, high hydrogen sulphide, gas already under contract, too small for one unit.
- Gives a rough revenue figure at an assumed methanol price.
- Ranks sites so the team calls the promising ones first, with every assumption written in the code and the output labelled as a rough screen.

## How it works

```mermaid
flowchart TD
    A[Site list: flow, CH4 %, H2S, current use] --> B[CH4 kg/h = flow x CH4% x 0.716]
    B --> C[Methanol t/yr = CH4 x 32/16 x efficiency x hours x uptime]
    A --> D{Red flags?}
    D --> D1[CH4 < 45%]
    D --> D2[H2S > 1000 ppm]
    D --> D3[Gas already under contract]
    C --> E{Fits one unit's size range?}
    C & D1 & D2 & D3 & E --> F[Score]
    F --> G[Ranked shortlist with reasons]
    G --> H[Site visit and gas analysis for the top few]
```

## Architecture

```mermaid
flowchart LR
    SRC[(Site data: EPA LMOP, farm lists, utilities)] --> SC[screener.score_site]
    SC --> RK[screener.rank]
    RK --> CRM[Sales / project pipeline]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (4 passed)
```

## Demo output

```text
ROUGH SCREEN, not an engineering estimate. Methanol price assumed $450/t.

  66.0  Landfill, TX               ~ 3298 t/yr  ~$1,484,000/yr  no flags
  21.9  Wastewater plant, CA       ~ 1847 t/yr  ~$  831,000/yr  gas already under a power contract
  11.1  Old landfill, OH           ~ 1303 t/yr  ~$  586,000/yr  low methane: may need upgrading
   4.3  Dairy farm, WI             ~  967 t/yr  ~$  435,000/yr  high H2S: needs cleanup before reforming
  -9.9  Food waste digester, NY    ~  255 t/yr  ~$  115,000/yr  too small for one unit
```

## What's in the repo

| File | What it does |
|---|---|
| `screener.py` | Methanol estimate, flags, scoring and ranking |
| `data/sites.json` | Five made-up sites |
| `demo.py` | Prints the ranked rough screen |
| `tests/` | Tests for the chemistry, flags and ranking |

## What I inferred, and the limits

I inferred this from Rise's public description of biogas-to-methanol units. The efficiency, uptime, unit size range and price are my assumptions, and this is a rough screen, not an engineering or financial estimate. It ignores the CO2 in biogas, which some routes can also convert.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
