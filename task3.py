#create function safe to move (dist) retrun true if dist >= 10 and false otherwise

def safe_to_move(dist):
	if dist >= 10:
		return True
	else:
		return False

dist = int(input("Enter distance : "))
print("Safe Criteria satisfy ? : ",safe_to_move(dist))
