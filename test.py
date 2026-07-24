def simple_question(*args, answer=10):
	return sum(args) - answer

print(simple_question(1,2,7))