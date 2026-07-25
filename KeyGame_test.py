import sys
key = False
print('Введите F а потом нажмите Enter:')
choice = input('---Ведите F---\n')
if choice == 'F':
    print('Вы подобрали ключ теперь можете отркыть дверь')
else:
    print('Вы прошли мимо')
    sys.exit()
if choice == 'F':
    do = input('нажмите ещё раз F чтобы открыть дверь\n')
if do == 'F':
    print('НЕВЕРОТЯТНО ТУТ НИЧЕГО!')
else:
    print('Вы ушли ак и не узнав что там')