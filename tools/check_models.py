"""Check the three working papers' interactive calculations.

For each paper, opens the built HTML page in a headless browser, sets a few
input combinations, reads the displayed outputs and compares them with an
independent Python implementation of the equations in each paper's Appendix A.
Also fails on any JavaScript error on the page.

Usage: python3 tools/check_models.py   (needs playwright and Chrome)
"""
import math, pathlib, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent


def m001(it, util, cap, cop, seas, dem):
    q = it * util / 100 * 8760 / 1000 * cap / 100
    out = q * cop / (cop - 1)
    used = out * seas / 100 * 0.9
    return {"r-cap": q, "r-hp": out / cop, "r-use": used,
            "r-hh": round(used * 1e6 / dem / 1000) * 1000, "r-tgt": used / 2700 * 100}


def m002(delay, cf, price, rate):
    e = 2900 * cf / 100 * 730 * delay
    rev = e * price / 1e6
    return {"r-gwh": e / 1000, "r-rev": rev,
            "r-tv": rev * (1 - (1 + rate / 100) ** (-delay / 12)), "r-co2": e * 0.37 / 1000}


def m003(avail, rate, price):
    twh = avail * rate / 100
    return {"r-twh": twh, "r-val": twh * price,
            "r-hh": round(twh * 1e9 / 3246 / 1000) * 1000, "r-co2": twh * 1e6 * 0.37 / 1e3}


CASES = [
    ("TOPBASCH_Lab001_Thermal_Infrastructure.html", ["it", "util", "cap", "cop", "seas", "dem"], m001,
     [(100, 70, 50, 3.5, 45, 6000), (200, 80, 70, 4.0, 60, 9000), (20, 40, 20, 2.5, 25, 3000)]),
    ("TOPBASCH_Lab002_Hornsea3_BA_Enhanced.html", ["delay", "cf", "price", "rate"], m002,
     [(2, 42, 68, 7), (6, 50, 84, 10), (12, 30, 58, 3)]),
    ("TOPBASCH_Lab003_SNSP_Paradox.html", ["avail", "rate", "price"], m003,
     [(15.8, 13.4, 60), (18, 5, 100), (12, 20, 40)]),
]


def num(text):
    t = text.replace("£", "").replace("€", "").replace(",", "").replace("%", "").strip()
    return float(t)


def main():
    fails = 0
    lines = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for fname, ids, model, cases in CASES:
            pg = b.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto((ROOT / fname).as_uri())
            pg.wait_for_timeout(300)
            for case in cases:
                for i, v in zip(ids, case):
                    pg.eval_on_selector(f"#{i}", "(el, v) => { el.value = v; el.dispatchEvent(new Event('input')); }", str(v))
                exp = model(*case)
                for k, e in exp.items():
                    raw = pg.inner_text(f"#{k}")
                    shown = num(raw)
                    # displayed values are rounded: allow half a unit of the last digit shown
                    clean = raw.replace(",", "").strip("£€% ")
                    dec = len(clean.split(".")[1]) if "." in clean else 0
                    tol = 0.5 * 10 ** -dec + 1e-9
                    if k == "r-hh":
                        tol = 500  # households are rounded to the nearest thousand
                    ok = abs(shown - e) <= tol
                    fails += not ok
                    lines.append(f"{'ok  ' if ok else 'FAIL'} {fname[:20]} {case} {k}: shown {shown:g}, expected {e:.3f}")
            svg = pg.eval_on_selector_all(".chart svg", "els => els.length")
            if errs or svg == 0:
                fails += 1
                lines.append(f"FAIL {fname}: JS errors {errs}, charts drawn {svg}")
            else:
                lines.append(f"ok   {fname}: no JS errors, chart drawn")
            pg.close()
        b.close()
    print("\n".join(lines))
    print(f"\n{len(lines) - fails} passed, {fails} failed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
