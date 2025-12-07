#function calling function
def read_sensor():
	return 15

def process():
	d = read_sensor()
	print("Distance : ",d)

process()
