# import random as rd
# from collections import namedtuple
#
# def question(x, y, z, *, answer=15):
# 	x**=7
# 	y*=x
# 	z-=x
# 	return 8*x*y + z*x + x*y*z - answer
#
# def simple_question(*args, answer=50):
# 	return sum(args) - answer
#
# def test_question(x,y,z):
# 	return 6*x**3 + 9*y**2 + 90*z - 25
#
# def fitness(question:Callable, *args, **kwargs) -> float:
# 	answer = question(*args, **kwargs)
# 	if answer == 0:
# 		return float('inf')
# 	else:
# 		return abs(1/answer)
#
# def best_solutions(question, solutions, survival_rate=0.1, print_round=None) -> list:
# 	evalueted_solutions = [(sol, fitness(question, *sol)) for sol in solutions]
# 	ranked_sols = sorted(evalueted_solutions,
# 						 key=lambda x: x[1],
# 						 reverse=True)
# 	if print_round:
# 		best = ranked_sols[0]
# 		print(f"""\
# 		Best Fit: {best[0]}
# 		Fitness: {best[1]}
# 		Round: {print_round}""")
# 	output = [sol for sol, fitness in ranked_sols]
# 	output_size = int(len(solutions)*survival_rate)
# 	return output[:output_size]
#
# def next_gen_sols(ranked_sols, output_size, mutation=0.0001) -> list:
# 	good_x = [sol[0] for sol in ranked_sols]
# 	good_y = [sol[1] for sol in ranked_sols]
# 	good_z = [sol[2] for sol in ranked_sols]
# 	new_sols = [(rd.choice(good_x)*rd.uniform(1-mutation, 1+mutation),
# 	             rd.choice(good_y)*rd.uniform(1-mutation, 1+mutation),
# 				 rd.choice(good_z)*rd.uniform(1-mutation, 1+mutation))
# 	            for _ in range(output_size)]
# 	return new_sols
#
# class GenAlg:
# 	def __init__(s, question, total_args:int, sol_size=10_000, sol_range=10_000, round_survival=0.1, **kwargs):
# 		s.solutions = [tuple(rd.uniform(-sol_range, sol_range) for _ in range(total_args))
# 		               for _ in range(sol_size)]
# 		s.question = question
# 		s.kwargs = kwargs
# 		s.sol_size = sol_size
# 		s.round_survival = round_survival
#
# 	def __call__(s, precision=5, max_iteration=100_000):
# 		for round in range(max_iteration):
# 			best_sols = best_solutions(s.question,
# 			           				   s.solutions,
# 			           				   survival_rate = s.round_survival,
# 			           				   print_round=round)
#
# 			if fitness(s.question, *best_sols[0]) > 10**precision:
# 				return best_sols[0]
#
# 			s.solutions = next_gen_sols(best_sols,
# 										output_size=s.sol_size)
#
# gen = GenAlg(question, 3)
# ans = gen(7)
# print(ans)
