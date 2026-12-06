
DEBUG = True

def press(state, command, special=False):
    if len(command) == 1:
        assert command in '0123456789'
        if state == '0':
            result = command
        else:
            result = state + command
    elif len(command) == 2:
        if command[0] == '*':
            result = str(int(state) * int(command[1]))
        else:
            assert command[0] == '/' 
            assert command[1] != '0'
            result = str(int(state) // int(command[1]))
    elif len(command) == 3:
        assert command == 'oct'
        result = oct(int(state))[2:]
    elif len(command) == 4:
        if command == 'bksp':
            if len(state) == 1:
                result = '0'
            else:
                result = state[:-1]
        else:
            assert command[0] in '0123456789'
            assert command[1:3] == '->'
            assert command[3] in '0123456789'
            result = state.replace(command[0], command[3])
    else:
        assert 1 == 0
    if not special or len(result)<=4:
        return result
    else:
        return state


def attempt(buttons, result):
    r = '0'
    for button in buttons:
        r = press(r, button)
    if r not in result:
        result[r] = buttons

s = '[9] [*9] [/2] [1->9] [oct] [bksp]'
s = '[9] [3] [0->4] [/3] [*6] [bksp] [*9] [oct] [1->9]'


buttons = list()
for button in s.split(' '):
    buttons.append(button[1:-1])
result = dict()


#### PART 1

attempt([], result)
for b1 in buttons:
    attempt([b1], result)
    for b2 in buttons:
        attempt([b1, b2], result)
        for b3 in buttons:
            attempt([b1, b2, b3], result)

for value, l in sorted(result.items()):
    if len(l) == 0:
        path = '(no buttons pushed)'
    else:
        path = ''.join('[' + s + ']' for s in l) 
    if DEBUG:
        print(f'{value}: {path}')
print('PART 1 sum =', sum(map(int, result)))


#### PART 2

to_be_processed = set()
to_be_processed.add('0')
processed = set()

while len(to_be_processed) > 0:
    item = to_be_processed.pop()
    processed.add(item)
    for button in buttons:
        result = press(item, button, special=True)
        if result not in processed and result not in to_be_processed:
            to_be_processed.add(result)

print('PART 2 sum =', sum(map(int, processed)))
