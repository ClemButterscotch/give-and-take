import matplotlib.pyplot as plt
import numpy as np

# these values store where in the willy and steve sequences we are
w = 0
s = 0

# returns willy's next term
def next_willy_term():
    global w
    w += 1
    return 1/(2*w-1)

# returns steve's next term
def next_steve_term():
    global s
    s += 1
    return 1/(2*s)

def alternate_add(repetitions):
    running_sums = []
    running_sum = 0
    for i in range(repetitions):
        running_sum += next_willy_term()
        running_sums.append(running_sum)
        running_sum -= next_steve_term()
        running_sums.append(running_sum)
    return running_sums

def uneven_add(willy_favor,steve_favor,repetitions):
    running_sums = [[] for _ in range(willy_favor + steve_favor)]
    running_sum = 0
    for i in range(repetitions):
        for j in range(willy_favor):
            running_sum += next_willy_term()
            running_sums[j].append(running_sum)
        for k in range(steve_favor):
            running_sum -= next_steve_term()
            running_sums[willy_favor+k].append(running_sum)
    return running_sums

alternate_add_results = alternate_add(100)
plt.plot(range(len(alternate_add_results)), alternate_add_results)
plt.show()

# uneven_add_results = uneven_add(1,2,100)
# for result in uneven_add_results:
#     plt.plot(result)
# plt.show()
# for changing_willy_favor in range(1,100):
#     approximate_values = []
#     for changing_steve_favor in range(1,100):
#         # I probably should've made it so this doesn't have to done every time...
#         w = 0
#         s = 0
#         approximate_value = uneven_add(changing_willy_favor,changing_steve_favor,100)[-1][-1]
#         approximate_values.append(approximate_value)
#     plt.plot(range(1,100),approximate_values)
# plt.show()