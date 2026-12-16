# apps/fetch_aeth2145.py
from scs import *
from extensions.fetch import fetch_json
from browser import aio

IMG_W = 500      # size of the picture box on screen
IMG_H = 375


def prettyBreed(folder):
    # dog.ceo folder names look like "beagle" or "hound-afghan" (breed-subbreed).
    # "hound-afghan" reads better as "Afghan Hound".
    parts = folder.split('-')
    if len(parts) >= 2:
        return (' '.join(parts[1:]) + ' ' + parts[0]).title()
    return folder.title()


async def load_dog(app):
    # Every request gets a number. If you click quickly, only the newest request
    # is allowed to update the screen, so old replies can't overwrite a new dog.
    app.requestId += 1
    myId = app.requestId
    app.loading = True
    app.error = None
    try:
        data = await fetch_json('https://dog.ceo/api/breeds/image/random')
        if isinstance(data, list):
            data = data[0]
        url = data['message']
        if not url.startswith('http'):
            raise Exception(url)          # the API puts its error text in 'message'
        if myId != app.requestId:
            return                        # a newer request has taken over
        parts = url.split('/')
        app.imageUrl = url
        app.breed = prettyBreed(parts[4]) if len(parts) > 4 else 'Unknown'
        app.count += 1
        print(f"load_dog: {app.breed} -> {url}")
    except Exception as e:
        if myId != app.requestId:
            return
        app.error = f"Error: {e}"
        print(app.error)
    app.loading = False


def onAppStart(app):
    app.width = 800
    app.height = 600
    app.imageUrl = ""
    app.breed = ""
    app.loading = True
    app.error = None
    app.count = 0
    app.requestId = 0
    aio.run(load_dog(app))


def onKeyPress(app, key):
    if key in ('space', ' ', 'n', 'r'):
        aio.run(load_dog(app))


def onMousePress(app, mouseX, mouseY):
    aio.run(load_dog(app))


def redrawAll(app):
    drawRect(0, 0, app.width, app.height, fill=rgb(255, 244, 225))
    drawLabel("Dog CEO API", app.width // 2, 35, size=26, bold=True, fill=rgb(120, 70, 20))
    drawLabel("SPACE or click for a new dog", app.width // 2, 65, size=13, fill=rgb(150, 110, 70))
    if app.loading:
        drawLabel("Fetching a good dog...", app.width // 2, app.height // 2, size=22, fill='brown')
        return
    if app.error:
        drawLabel(app.error, app.width // 2, app.height // 2, size=14, fill='red')
        return
    drawLabel(f"Breed: {app.breed}", app.width // 2, 110, size=22, bold=True, fill=rgb(80, 50, 20))
    drawLabel(app.imageUrl, app.width // 2, 140, size=10, fill=rgb(120, 120, 120))

    # the picture itself (the original code never drew it)
    imgY = 170 + IMG_H // 2 
    drawRect(app.width // 2 - IMG_W // 2 - 6, imgY - IMG_H // 2 - 6, IMG_W + 12, IMG_H + 12,
             fill=rgb(120, 70, 20))
    try:
        drawImage(app.imageUrl, app.width // 2, imgY, align='center', width=IMG_W, height=IMG_H)
    except Exception as e:
        drawLabel("Couldn't draw the image: " + str(e), app.width // 2, imgY, size=12, fill='white')

    drawLabel(f"Dogs seen: {app.count}", app.width // 2, app.height - 25, size=14,
              fill=rgb(150, 110, 70))
