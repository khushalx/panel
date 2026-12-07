import asyncio

import panel as pn

pn.extension(loading_indicator=True)
start = pn.widgets.Button(label="Start analysis", button_type="primary")
finish = pn.widgets.Button(label="Finish analysis")
gate = None


async def calculate(clicked):
    global gate
    if not clicked:
        yield "Ready"
        return
    gate = asyncio.Event()
    yield pn.ui.Column("Analysis: 50% complete", pn.indicators.Progress(value=50))
    await gate.wait()
    yield "Analysis complete"


def complete(event):
    if gate is not None:
        gate.set()


finish.on_click(complete)
pn.Column(
    "# Incremental analysis", pn.Row(start, finish), pn.bind(calculate, start), width=700
).servable()
