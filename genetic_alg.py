import random as rd

def question(x, y, z, *, answer=15):
	x**=701
	y*=x
	z/=x
	return 81*x**y + z**x + x*y*z - answer

def simple_question(*args, answer=10):
	return sum(args) - answer


def fitness(question:Callable, *args, **kwargs) -> float:
	answer = question(*args, **kwargs)
	if answer == 0:
		return float('inf')
	else:
		return abs(1/answer)

class GenAlg:
	def __init__(s, question, *args, *, **kwargs, sol_size=10000, sol_range=10000):
		s.solutions = [tuple(rd.uniform(-sol_range, sol_range) for _ in args)
					   for _ in range(sol_size)]
		s.sol_size = sol_size
		s.question = question
		s.args = args
		s.kwargs = kwargs

	def rank_solutions(s, solutions, output_size=1000, print_best=True) -> list:
		evalueted_solutions = [(sol, fitness(s.question, *sol)) for sol in s.solutions]
		ranked_sols = sorted(evalueted_solutions,
							 key=lambda x: x[1],
							 reverse=True)
		if print_best:
			best = ranked_sols[0]
			print(f'Best Fit: {best[0]}\nFitness: {best[1]}')
		return ranked_sols[:output_size]

	def next_gen_sols(s, ranked_sols, mutation=1.1) -> list:
		good_x = [sol[0][0] for sol in ranked_sols]
		good_y = [sol[0][1] for sol in ranked_sols]
		good_z = [sol[0][2] for sol in ranked_sols]
		new_sols = [tuple(rd.choice(good_x)*rd.uniform(-mutation, mutation),
						  rd.choice(good_y)*rd.uniform(-mutation, mutation),
						  rd.choice(good_z)*rd.uniform(-mutation, mutation))
					for _ in range(s.sol_size)]
		return new_sols
	
	def __call__(s):
		