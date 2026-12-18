# apps/fetch_mary59612.py
from scs import *
from extensions.fetch import fetch_json
from browser import aio

def wrap(text, width=48):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        lines.append(cur)
    return lines

async def load_fact(app):
    app.loading = True
    app.error = None
    try:
        data = await fetch_json('https://catfact.ninja/fact')
        if isinstance(data, list):
            data = data[0]
        app.fact = data['fact']
        app.length = data['length']
        app.lines = wrap(app.fact)
        app.history.append(app.fact)
        print(f"load_fact: {app.fact}")
    except Exception as e:
        app.error = f"Error: {e}"
        print(app.error)
    app.loading = False

def onAppStart(app):
    app.width = 800
    app.height = 500
    app.fact = ""
    app.length = 0
    app.lines = []
    app.history = []
    app.loading = True
    app.error = None
    aio.run(load_fact(app))

def onKeyPress(app, key):
    if key in ('space', 'n', 'r'):
        aio.run(load_fact(app))

def onMousePress(app, mouseX, mouseY):
    aio.run(load_fact(app))

def redrawAll(app):
    drawRect(0, 0, app.width, app.height, fill=gradient(rgb(40, 30, 70), rgb(20, 15, 40), start='top'))
    drawLabel("Cat Facts API", app.width//2, 40, size=26, bold=True, fill=rgb(255, 210, 120))
    drawLabel("SPACE or click for a new fact", app.width//2, 68, size=13, fill=rgb(170, 160, 200))
    if app.loading:
        drawLabel("Asking the cats...", app.width//2, app.height//2, size=20, fill='white')
        return
    if app.error:
        drawLabel(app.error, app.width//2, app.height//2, size=14, fill='red')
        return
    y = 150
    for line in app.lines:
        drawLabel(line, app.width//2, y, size=18, fill=rgb(235, 235, 255))
        y += 30
    drawLabel(f"Fact length: {app.length} characters  |  Facts read: {len(app.history)}",
              app.width//2, app.height - 25, size=13, fill=rgb(150, 150, 190))
def main():
    runapp(900,900)
main
