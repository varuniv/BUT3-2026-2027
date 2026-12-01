#!/usr/bin/env python
from math import *
import svgwrite 
#dessin  = svgwrite.Drawing('exercice_1.svg', size=(800,600))
#triangle=[(0,0),(400,0),(200,300)]
#triangle2=[(0,300),(400,300),(200,0)]
#
#
#dessin.add(dessin.polygon(triangle, fill='#0000FF',\
#                          stroke="#000000", opacity=0.7 ))
#dessin.add(dessin.polygon(triangle2, fill="#FF0000",\
#                          stroke="#000000", opacity=0.7 ))


def translater(input, vectTrans):
  x,y=input
  tx,ty=vectTrans
  return ((x+tx, y+ty))

def rotation(point, angle):
 x, y = point


 out=(x*cos(angle)-y*sin(angle),x*sin(angle)+y*cos(angle))
 return out


def prodMatVect(Mat, Vect ):
    x, y = Vect
    ( (a11,a12), (a21, a22) ) = Mat

    x2 = a11 * x + a12 * y
    y2 = a21 * x + a22 * y

    return (x2,y2)


def Matrotation(angle):
    return (((cos(angle), -sin(angle)),
            (sin(angle), cos(angle))))

def Matdilatation(coefDilatation):
  return ((coefDilatation,0),
                  (0, coefDilatation))

def prodMatMat(MatA, MatB ):

   ( (a11,a12), (a21, a22) ) = MatA
   ( (B11,B12), (B21, B22) ) = MatB

   return ( (a11*B11+a12* B21 , a11*B12+a12* B22 ), ( a21*B11+a22* B21 , a21*B12+a22* B22 ) )


def compose(points,triangles):
  liste_point=[]
  colors=("blue","red","green","purple","yellow","white","coral","darkblue")
  for i in range(0,len(triangles)//3):
      print(triangles[3*i],triangles[3*i+1],triangles[3*i+2])
      dessin.add(dessin.polygon((points[triangles[3*i]],points[triangles[3*i+1]],points[triangles[3*i+2]]), fill=colors[(i%(len(colors)*1))//1],  opacity=0.5,stroke='black'))

                    
dessin = svgwrite.Drawing('cat_5.svg', size=(1000,800))

carre=[(100,100),(100,-100),(-100,-100),(-100,100)]

trans=(300,300)

angle = pi/4
coef = 0.5

aux=100
point_chat = [ (-100, -70), (-100, 0),(-50, 0), (0, -30), (50, 0), (100, 0), (100, -70), (0, 50),]
triangles_chat = [0, 1, 2, 2, 3, 4, 4, 5, 6, 1, 5, 7]

for i in range(0,5): 
  point_chat = [rotation(translater(prodMatVect(Matdilatation(coef+i**0.5),p),trans),angle) for p in point_chat]
  compose(point_chat,triangles_chat)


dessin.save()

430814