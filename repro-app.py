import pandas as pd
import panel as pn

pn.extension("tabulator")
df = pd.DataFrame({
    "project": ["Solar", "Wind", "Storage"],
    "region": ["East", "West", "East"],
    "score": [85, 75, 40],
})
mask = df.score >= 60
region = pn.widgets.Select(name="Region", options={"All": None, "East": "East", "West": "West"})
table = pn.widgets.Tabulator(df, show_index=False)
table.add_filter(lambda frame: mask)
table.add_filter(region, "region")
app = pn.Column(region, table)
app.servable()
