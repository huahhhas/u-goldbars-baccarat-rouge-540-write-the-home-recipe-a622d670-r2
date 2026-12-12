import os

TEXT = (
    "Crystal-sugar extrait, inspired by Baccarat Rouge 540 (not its formula) "
    "— 10g batch, ~20%. Aroma chemicals/pre-dilutions: perfumery supplier; "
    "perfumer's alcohol: pharmacy. Weigh on 0.01g "
    "scale: ambroxan 0.50g, Iso E Super 0.15, cedarwood 0.25, fir balsam "
    "0.10, oakmoss 10% 0.05, Amber Xtreme 1% 0.10, Hedione 0.40, jasmine "
    "sambac 10% 0.20, Safraleine 10% (saffron note) 0.15, ethyl maltol "
    "0.10 =2.00g concentrate. Warm 7.85g alcohol to ~35°C (water bath, "
    "flammable—no flame), dissolve ethyl maltol+ambroxan first, add "
    "base→heart→top in list order, then 0.15g DPG; total 10.00g. Cap, "
    "shake, macerate dark/cool 21-28 days, shake daily wk1. Check: "
    "day1 saffron-jasmine sparkle, sharp; day7 jasmine blooms; day21 "
    "cotton-candy amber over woody skin-musk; filter if cloudy. Too "
    "sweet:+0.05 cedar, less ethyl "
    "maltol next batch; too sharp: rest 7 more days. Ethyl maltol/"
    "amberwoods overdose fast; keep oakmoss low (IFRA/allergy), "
    "patch-test, spray pulse points, store cool/dark."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
