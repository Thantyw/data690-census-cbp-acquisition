from pathlib import Path
import pandas as pd, html
DATA=Path("data/cbp_2023_table_selected_states.csv")
OUT=Path("results/tables"); OUT.mkdir(parents=True,exist_ok=True)
df=pd.read_csv(DATA,dtype={"state":str}); df["state"]=df["state"].str.zfill(2)
assert set(df["state"])=={"10","11","24","42","51"}
for c in ["ESTAB","EMP","PAYQTR1","PAYANN"]:
    assert df[c].notna().all() and (df[c]>=0).all()
machine=df[["state","Geography","ESTAB","EMP","PAYQTR1","PAYANN"]].copy()
machine.to_csv(OUT/"CBP_Table_2023_Business_Measures.csv",index=False)
disp=df.copy()
disp["Establishments"]=disp.ESTAB.map(lambda x:f"{x:,.0f}")
disp["Employment"]=disp.EMP.map(lambda x:f"{x:,.0f}")
disp["Q1 payroll"]=disp.PAYQTR1.map(lambda x:f"${x/1_000_000:,.1f}B")
disp["Annual payroll"]=disp.PAYANN.map(lambda x:f"${x/1_000_000:,.1f}B")
trs="\n".join(f"<tr><th scope='row'>{html.escape(r.Geography)}</th><td>{r.Establishments}</td><td>{r.Employment}</td><td>{r['Q1 payroll']}</td><td>{r['Annual payroll']}</td></tr>" for _,r in disp.iterrows())
page=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Selected County Business Patterns Measures by Geography, 2023</title><style>
body{{font-family:Arial,sans-serif;max-width:1050px;margin:2rem auto;padding:0 1rem;color:#111}} h1{{margin-bottom:.25rem}} .subtitle{{margin-top:0}}
table{{border-collapse:collapse;width:100%;margin-top:1.25rem}} caption{{text-align:left;font-weight:bold;margin-bottom:.5rem}}
th,td{{padding:.7rem .8rem;border-bottom:1px solid #bbb}} thead th{{border-top:2px solid #222;border-bottom:2px solid #222}}
tbody th{{text-align:left;font-weight:normal}} td{{text-align:right;font-variant-numeric:tabular-nums}} .note{{font-size:.95rem;margin-top:1rem}}
</style></head><body><h1>Selected County Business Patterns Measures by Geography, 2023</h1>
<p class="subtitle">County Business Patterns • Total for all sectors</p>
<table><caption>Selected business measures for five jurisdictions</caption><thead><tr><th scope="col">Geography</th><th scope="col">Establishments</th><th scope="col">Employment</th><th scope="col">Q1 payroll</th><th scope="col">Annual payroll</th></tr></thead><tbody>{trs}</tbody></table>
<p class="note"><strong>Note:</strong> Payroll is displayed in nominal billions of dollars. Source data store PAYQTR1 and PAYANN in thousands of dollars; the downloadable CSV preserves those original source units.</p>
<p class="note"><strong>Source:</strong> U.S. Census Bureau, County Business Patterns (CBP), 2023. NAICS2017 00 (Total for all sectors); LFO 001; EMPSZES 001.</p></body></html>"""
(OUT/"CBP_Table_2023_Business_Measures.html").write_text(page,encoding="utf-8")
print(machine.to_string(index=False))
print("PASS: Python CSV and accessible HTML created.")
