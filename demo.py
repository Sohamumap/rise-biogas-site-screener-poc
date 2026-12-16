import json
from screener import rank
print("ROUGH SCREEN, not an engineering estimate. Methanol price assumed $450/t.\n")
for r in rank(json.load(open("data/sites.json"))):
    print(f"{r['score']:6}  {r['site']:26} ~{r['methanol_tpy']:>5} t/yr  ~${r['revenue_usd_y']:>9,.0f}/yr  {'; '.join(r['flags']) or 'no flags'}")
