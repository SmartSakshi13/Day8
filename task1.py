''' create a function robot_intro(name,speed) print Robot R1 runs at 2.5 m/s '''
def robot_intro(name,speed):
	print(f"Robot {name} runs at {speed}m/s")

name = input("Enter name of robot : ")
speed = float(input("Enter robot's speed : "))

robot_intro(name,speed)
