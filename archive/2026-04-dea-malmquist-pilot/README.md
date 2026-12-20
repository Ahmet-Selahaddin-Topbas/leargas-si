# DEA + Malmquist pilot (April 2026)

An early attempt to give Léargas SI a quantitative core: renewable-electricity efficiency of eight North Seas countries (Belgium, Denmark, Germany, Ireland, Luxembourg, Netherlands, Norway, Sweden), scored with Data Envelopment Analysis and tracked from 2019 to 2022 with the Malmquist productivity index.

## What it does

- **Model:** CCR input-oriented DEA, solved as a linear programme (`scipy.optimize.linprog`). Four DEA runs give the Malmquist index, split into efficiency change (EC) and technical change (TC), with TFP = EC × TC.
- **Inputs:** installed renewable capacity (GW) and land area (1,000 km²).
- **Outputs:** renewable electricity generation (TWh) and renewable share of electricity (%).

## Run it

```
pip install numpy scipy
python dea_malmquist_pilot.py
```

It prints efficiency scores for both years, EC, TC and TFP for each country, then the same results as JSON.

## Provenance

The code was written and run once in April 2026, inside an AI-assisted working session, as inline code. It was not kept as a file at the time. In December 2026 it was recovered word for word from the session record, saved here, and re-run: it reproduces every value shown in the April 2026 results page.

## Limits

- **The data are not verified.** The figures were entered by hand, rounded, from web search results. The labels "Eurostat, IRENA, EEA" in the code are as written in April 2026; the figures have not been checked against those datasets.
- **A small pilot.** Eight countries, two years, two inputs and two outputs. Land area is the same in both years, and a percentage (renewable share) is used as a CCR output. Both choices would need revisiting in a real study.
- **Not developed further.** The planned next step, adding a political or social variable, was not done. The pilot is not used in the published papers.
