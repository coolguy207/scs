from scs import *
from extensions.local_storage import set as ls_set 
from extensions.local_storage import get as ls_get
#modle were you keep vareables 
def onAppStart(app):
    app.cookieR=100
    app.scoreX=5
    app.cookieX=200
    app.cookieY=200
    app.RX=350
    app.RY=350
    app.RW=50
    app.RH=50
    app.time=0
    app.cost=ls_get("simple_cost", 10)
    app.presspower=ls_get("simple_presspower", 1)
    app.score=ls_get("simple_score", 0)
    app.shop="red"
#controler were you chang them/ interact with code 
def save(app, app.cost, app.score, app.presspower):
    ls_set("simple_score", app.score)
    ls_set("simple_cost", app.cost)
    ls_set("simple_presspower", app.presspower)
def onStep(app, app.cost, app.score, app.presspower):
    if app.cost<=app.score:
        app.shop="green"
    else:
        app.shop="red"
    app.time+=1
    if app.time==360:
        save(app)
        app.time=0
def cheackhit(app, x, y):
    if (abs(app.cookieX-x )<app.cookieR and abs(app.cookieY-y )<app.cookieR):
        print("hit")
        app.cookieR-=10
        app.score+=app.presspower
    if (x>app.RX and y>app.RY and y<app.RY+app.RH and x<app.RX+app.RW) and app.score>=app.cost:
        app.score-=app.cost
        print("good")
        app.cost*=2
        app.presspower+=1
        save(app, app.cost, app.score, app.presspower)
def onMousePress(app, x, y):
    cheackhit(app, x,y)
    app.scoreX=5

        
def onMouseRelease(app, x, y):
    app.cookieR=100



#view the product just shapes  
def redrawAll(app):
       
        drawRect(app.RX,app.RY,app.RW,app.RH, fill=app.shop)
        drawLabel(app.cost, app.RX+20, app.RY-10, size=25, align='center')
        #cookie
        drawCircle(app.cookieX,app.cookieY,app.cookieR, fill='saddlebrown')
        
        #score
        drawLabel(app.score, app.scoreX, 32, size=80, align='left')
def main():
    runApp(400,400)
    
main()