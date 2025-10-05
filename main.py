from turtle import Turtle,Screen
import pandas
turtle = Turtle()
screen = Screen()
screen.title("U.S. States Game")
image="blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
data = pandas.read_csv("50_states.csv")
states = data.state
all_states = states.to_list()

while True:

    answer_state=screen.textinput(title="Guess a state",prompt="What is another state?")
    answer_state = answer_state.lower()
    answer_state = answer_state.title()
    if answer_state in all_states:
        t=Turtle()
        t.hideturtle()
        t.penup()
        state_data=data[data.state == answer_state]
        t.goto(state_data.x.item(),state_data.y.item())
        t.write(answer_state)
    else:
        break

screen.exitonclick()
