# =====================================================================
# Léargas SI — DEA + Malmquist pilot (April 2026)
# Provenance : Written and run once in April 2026 inside an AI-assisted
#              working session, as inline code; not kept as a file then.
#              Recovered word for word from the session record in
#              December 2026 (only HTML escaping undone) and re-run: it
#              reproduces every value in the April 2026 results page.
# Data       : Hand-entered, rounded figures from web search results.
#              The source labels below are as written in April 2026; the
#              figures have NOT been verified against those datasets.
# Status     : One-off pilot. Not used in the published Léargas SI papers.
# Everything below this header is the original code, unchanged.
# =====================================================================

import numpy as np
from scipy.optimize import linprog
import json

countries = ['Belgium', 'Denmark', 'Germany', 'Ireland', 'Luxembourg', 'Netherlands', 'Norway', 'Sweden']
codes     = ['BEL', 'DEN', 'GER', 'IRL', 'LUX', 'NLD', 'NOR', 'SWE']

# ── DATA ────────────────────────────────────────────────────
# Inputs:  [Installed Renewable Capacity (GW), Land Area (1000 km²)]
# Outputs: [Renewable Electricity Generation (TWh), RE Share in Electricity (%)]
# Sources: Eurostat SHARES 2022, IRENA 2022, EEA 2023

inp22 = np.array([
    [12.7, 30.5],   # Belgium
    [17.5, 42.9],   # Denmark
    [130.0,357.1],  # Germany
    [6.4,  70.3],   # Ireland
    [0.65,  2.6],   # Luxembourg
    [22.0, 41.5],   # Netherlands
    [43.0,385.0],   # Norway
    [51.0,450.0],   # Sweden
])

out22 = np.array([
    [30.0, 28.0],   # Belgium
    [34.0, 74.0],   # Denmark
    [256.0,44.0],   # Germany
    [18.0, 40.0],   # Ireland
    [0.7,  22.0],   # Luxembourg
    [48.0, 38.0],   # Netherlands
    [154.0,95.0],   # Norway
    [152.0,87.0],   # Sweden
])

inp19 = np.array([
    [8.5,  30.5],
    [13.0, 42.9],
    [110.0,357.1],
    [4.5,  70.3],
    [0.5,   2.6],
    [12.0, 41.5],
    [38.0,385.0],
    [45.0,450.0],
])

out19 = np.array([
    [22.0, 21.0],
    [28.0, 65.0],
    [218.0,38.0],
    [13.0, 33.0],
    [0.55, 15.0],
    [28.0, 20.0],
    [148.0,93.0],
    [141.0,83.0],
])

# ── CCR INPUT-ORIENTED DEA ──────────────────────────────────
def run_dea(X, Y, X_ref=None, Y_ref=None):
    """Evaluate each row of (X,Y) against frontier formed by (X_ref, Y_ref)."""
    if X_ref is None: X_ref, Y_ref = X, Y
    n_ref = X_ref.shape[0]
    n_eval= X.shape[0]
    m = X_ref.shape[1]
    s = Y_ref.shape[1]

    # normalise by reference frontier
    xsc = X_ref.max(axis=0)
    ysc = Y_ref.max(axis=0)
    Xrn = X_ref / xsc;  Yrn = Y_ref / ysc
    Xen = X     / xsc;  Yen = Y     / ysc

    scores = []
    for k in range(n_eval):
        c = np.zeros(1 + n_ref); c[0] = 1.0

        A_out = np.zeros((s, 1+n_ref))
        A_out[:,1:] = -Yrn.T
        b_out = -Yen[k]

        A_in = np.zeros((m, 1+n_ref))
        A_in[:,0]  = -Xen[k]
        A_in[:,1:] =  Xrn.T
        b_in = np.zeros(m)

        A = np.vstack([A_out, A_in])
        b = np.concatenate([b_out, b_in])
        bounds = [(0, None)] + [(0, None)]*n_ref

        res = linprog(c, A_ub=A, b_ub=b, bounds=bounds, method='highs')
        scores.append(round(res.x[0], 4) if res.success else np.nan)
    return np.array(scores)

# ── FOUR DEA RUNS FOR MALMQUIST ─────────────────────────────
D_tt   = run_dea(inp19, out19)                          # t  vs t  frontier
D_t1t1 = run_dea(inp22, out22)                          # t+1 vs t+1 frontier
D_t_t1 = run_dea(inp22, out22, inp19, out19)            # t+1 DMUs vs t  frontier
D_t1_t = run_dea(inp19, out19, inp22, out22)            # t  DMUs vs t+1 frontier

# Efficiency Change: how much closer each DMU got to its own frontier
EC  = D_t1t1 / D_tt
# Technical Change: did the frontier itself move forward?
TC  = np.sqrt((D_tt / D_t1_t) * (D_t_t1 / D_t1t1))
# TFP
TFP = EC * TC

# ── PRINT ────────────────────────────────────────────────────
print(f"{'Country':<14} {'Eff 2019':>9} {'Eff 2022':>9} {'EC':>7} {'TC':>7} {'TFP':>7}")
print("-"*60)
for i,c in enumerate(countries):
    print(f"{c:<14} {D_tt[i]:>9.4f} {D_t1t1[i]:>9.4f} {EC[i]:>7.4f} {TC[i]:>7.4f} {TFP[i]:>7.4f}")

# ── JSON for visualization ───────────────────────────────────
result = {
    "countries": countries,
    "codes": codes,
    "eff_2019": D_tt.tolist(),
    "eff_2022": D_t1t1.tolist(),
    "EC": EC.tolist(),
    "TC": TC.tolist(),
    "TFP": TFP.tolist(),
    "re_share_2022": [28,74,44,40,22,38,95,87],
    "re_gen_2022":   [30,34,256,18,0.7,48,154,152],
    "cap_2022":      [12.7,17.5,130,6.4,0.65,22,43,51],
}
print("\nJSON:")
print(json.dumps(result))
