print('1 - Готовый автомат №5')
print('2 - Ввести свой автомат')
choice = input('Выбор: ').strip()

while choice not in {'1', '2'}:
    choice = input('Введите 1 или 2: ').strip()

if choice == '1':
    alphabet = ['a', 'b']
    start = 'q0'
    finals = {'q5', 'q6'}
    delta = {
        'q0': {'a': 'q1', 'b': 'q4'},
        'q1': {'a': 'q4', 'b': 'q2'},
        'q2': {'a': 'q5', 'b': 'q2'},
        'q3': {'a': 'q2', 'b': 'q6'},
        'q4': {'a': 'q1', 'b': 'q2'},
        'q5': {'a': 'q5', 'b': 'q2'},
        'q6': {'a': 'q3', 'b': 'q5'},
    }
else:
    alphabet = list(dict.fromkeys(input('Алфавит (через пробел): ').split()))
    states = list(dict.fromkeys(input('Состояния (через пробел): ').split()))

    while not states:
        states = list(dict.fromkeys(input('Введите хотя бы одно состояние: ').split()))

    start = input('Начальное состояние: ').strip()
    while start not in states:
        start = input('Нет такого состояния, ещё раз: ').strip()

    finals = set(input('Финальные состояния (через пробел): ').split())
    while not finals.issubset(states):
        finals = set(input('Есть неизвестные состояния, ещё раз: ').split())

    delta = {}
    print('Переходы (автомат должен быть полным):')
    for state in states:
        delta[state] = {}
        for symbol in alphabet:
            target = input(f'  {state} по {symbol} -> ').strip()
            while target not in states:
                target = input('  Нет такого состояния, ещё раз: ').strip()
            delta[state][symbol] = target



reachable = {start}
queue = [start]

for state in queue:
    for symbol in alphabet:
        target = delta[state][symbol]
        if target not in reachable:
            reachable.add(target)
            queue.append(target)

print('\nДостижимые состояния:', sorted(reachable))

def format_group(group):
    return '{' + ', '.join(sorted(group)) + '}'

def format_partition(groups):
    return '{ ' + ', '.join(format_group(group) for group in groups) + ' }'

classes = [
    group for group in (reachable - finals, reachable & finals) if group
]
print('\n0-эквивалентность')
print('≡⁰ =', format_partition(classes))

step = 0

while True:
    step += 1
    print(f'\n--- k = {step} ---')

    class_of = {
        state: index
        for index, group in enumerate(classes, start=1)
        for state in group
    }
    new_classes = []

    for group in classes:
        buckets = {}
        for state in sorted(group):
            signature = tuple(
                class_of[delta[state][symbol]] for symbol in alphabet
            )
            buckets.setdefault(signature, set()).add(state)

        if len(buckets) == 1:
            print(f'Класс {format_group(group)} не делится.')
        else:
            print(f'Класс {format_group(group)} делится:')
            for signature, subgroup in buckets.items():
                details = ', '.join(
                    f'{symbol} → C{target_class}'
                    for symbol, target_class in zip(alphabet, signature)
                )
                print(f'  {format_group(subgroup)} ({details})')

        new_classes.extend(buckets.values())

    print(f'≡^{step} =', format_partition(new_classes))
    if new_classes == classes:
        print(f'Разбиение стабилизировалось на шаге {step - 1}.')
        break

    classes = new_classes

class_of = {
    state: index
    for index, group in enumerate(classes, start=1)
    for state in group
}

print('\nКлассы эквивалентности:')
for index, group in enumerate(classes, start=1):
    print(f'  C{index} = {format_group(group)}')

print(f'\nНачальное состояние: C{class_of[start]}')
final_names = [
    f'C{index}'
    for index, group in enumerate(classes, start=1)
    if group & finals
]
print('Финальные состояния:', ', '.join(final_names) or 'нет')

print('\nПереходы минимального ДКА:')
for index, group in enumerate(classes, start=1):
    representative = min(group)
    for symbol in alphabet:
        target = delta[representative][symbol]
        print(f'  C{index} по {symbol} -> C{class_of[target]}')