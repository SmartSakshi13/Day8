def filter_noise(value):
	if value < 0:
		return 0
	return value

print(filter_noise(100))
