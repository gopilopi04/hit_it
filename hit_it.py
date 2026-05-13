from turtle import *
class Sprite(Turtle):
    def __init__(self,x,y,step=10,shape="circle",color='black'):
        super().__init__()
        self.penup()
        self.goto(x,y)
        self.step=step
        self.shape(shape)
        self.color(color)
    def move_up(self):
        self.goto(self.xcor(),self.ycor()+self.step)
        
    def move_left(self):
        self.goto(self.xcor()-self.step,self.ycor())

    def move_down(self):
        self.goto(self.xcor(),self.ycor()-self.step)
    
    def move_right(self):
        self.goto(self.xcor()+self.step,self.ycor())
    def is_collide(self,enemy):
        dist=self.distance(enemy.xcor(),enemy.ycor())
        if dist < 30:
           return True
        if dist > 30:
           return False
    def set_move(self,x_start,y_start,x_end,y_end):
        self.x_start=x_start
        self.y_start=y_start
        self.x_end=x_end
        self.y_end=y_end
        self.goto(x_start,y_start)
        self.setheading(self.towards(x_end,y_end))
        
    def make_step(self):
        self.forward(self.step)
        if self.distance(self.x_end,self.y_end)<self.step:
            self.set_move(self.x_end,self.y_end,self.x_start,self.y_start)

Player=Sprite(0,-30,10,'circle','yellow')
kill1=Sprite(0,50,25,'square','red')
kill1.set_move(200,50,-200,50)
kill1.speed(100)
kill2=Sprite(0,150,25,'square','red')
kill2.set_move(-200,150,200,150)
kill2.speed(100)
finish=Sprite(0,250,0,'triangle','green')
scr=Player.getscreen()
scr.listen()
scr.onkey(Player.move_up,'w')
scr.onkey(Player.move_left,'a')
scr.onkey(Player.move_down,'s')
scr.onkey(Player.move_right,'d')
total=0
while total !=3:
    kill1.make_step()
    kill2.make_step()
    if kill1.is_collide(Player)==True:
        break
    if kill2.is_collide(Player)==True:
        break
    if finish.is_collide(Player)==True:
        Player.goto(0,-30)
        total+=1
    

kill1.hideturtle()
kill2.hideturtle()
