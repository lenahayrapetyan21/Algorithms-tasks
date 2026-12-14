def avtomat(text, table, start_s, final_s):
    state = start_s
    positions = []
    for i, x in enumerate(text):
        key = (state, x)
        if key not in table:
            state = start_s
        else:
            state = table[key]
        if state in final_s:
            positions.append(i - 2)
    return positions
table = {
    (0, 'd'): 1,
    (0, 'o'): 0,
    (0, 'g'): 0,
    (1, 'd'): 1,
    (1, 'o'): 2,
    (1, 'g'): 0,
    (2, 'd'): 1,
    (2, 'o'): 0,
    (2, 'g'): 3,
    (3, 'd'): 1,
    (3, 'o'): 0,
    (3, 'g'): 0
}
start_s = 0
final_s = {3}
text = "ddogdoggdog"
result = avtomat(text, table, start_s, final_s)
if result:
    print( result)
else:
    print("No")
