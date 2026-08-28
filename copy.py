# import random as rd
#
# def question():
# 	pass
#
# def test_question(*args, answer=10):
# 	return sum(args) - answer
#
#
# def fitness(question, *args, **kwargs):
# 	r = question(*args, **kwargs)
# 	return abs(1/r)
#
# sol_size = 3
# sol_ammnt = 10_000
# sol_range = 10_000
# solutions = [tuple(rd.uniform(-sol_range, sol_range) for _ in range(sol_size))
# 			 for _ in range(sol_ammnt)]
#
# for round in range(100_000):
#
# 	evaluated_sols = [(s, fitness(test_question, *s)) for s in solutions]
# 	ranked_sols = sorted(evaluated_sols,
# 						 key=lambda x: x[1],
# 						 reverse=True)
# 	best_sols = ranked_sols[:1000]
# 	print(f"""\
# 	Best Sol: {best_sols[0][0]}
# 	Fitness: {best_sols[0][1]}
# 	Round: {round}""")
#
# 	good_x = [s[0][0] for s in best_sols]
# 	good_y = [s[0][1] for s in best_sols]
# 	good_z = [s[0][2] for s in best_sols]
# 	new_gen = [(rd.choice(good_x),
# 				rd.choice(good_y),
# 				rd.choice(good_z))
# 			   for _ in range(sol_ammnt)]
	
