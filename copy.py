import random as rd

def question():
	pass

def test_question(*args, asnwer=10):
	return sum(args) - answer


def fitness(question, *args, **kwargs):
	r = question(*args, **kwargs)
	return abs(1/r)

class GenAlg:
	def __init__(s, question, *args, **kwargs, sol_size=10_000, sol_range=10_000):
		s.question = question
		s.args = args
		s.kwargs = kwargs
		s.initial_solutions = [(rd.uniform(-sol_range, sol_range) for _ in args)
							   for _ in range(sol_size)]
	
