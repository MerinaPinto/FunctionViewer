from p5 import *

x = -250 
s = 5 #speed 

def setup():
  createCanvas(500,500)
  background("black")
  translate(250,250)
  drawTickAxes()
  
def draw(): 
  global x, s 
  translate(250,250)
  stroke("green")
  strokeWeight(4)

  y = greenline(x+1)
  
  line(x,y,x+s,y+s)
  
  #x = x + s
  #y = y + s
  
  #each time, line increase by ""
  stroke("pink")
  strokeWeight(4)

  y = pinkline(x)
  nextY = pinkline(x+s)

  line(x,y,x+s,nextY)
  #x = x + s
  #y = y + s

  stroke("red")
  strokeWeight(4)

  y = parabola(x)
  newY = parabola(x+s)
  point(x+s,newY)
  line(x,y,x+s,newY)
  
  x = x + s
  y = y + s

  
def greenline(x):
  m = 1 
  b = 0 
  return m * x + b   # y = x 

#f(x) = m * x + b --function notation 
#y = m * x + b -- coordinate notation 
#y = f(x)
#y = x

def pinkline(x):
  m = 1
  a = 25
  return m * x + a

def parabola(x):
  h  = 100 #x coordinate of the min/max point 
  c = -0.5 #thickness - inversely proportionate 
  k = -50 #y coordinate of the min/max point 
  return c * (x-h) ** 2 + k
