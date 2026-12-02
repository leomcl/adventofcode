def solve_part_one(program):
    current = 'r'
    total = 0

    for target in program:
        t = NUMBERS[target]
        c = NUMBERS[current]
        total += find_distance(c, t)
        current = target

    return total

def find_distance(current, target):
    if current == 6:
        current = 0
    if target == 6:
        target = 0

    x = target - current
    if x <= 0:
        return x + 6

    return x

def program_to_numbers(program):
    numbers = []
    for p in program:
        numbers.append(NUMBERS[p])

    return numbers


def numbers_to_colours(numbers):
    colours = ""
    for n in numbers:
        colours += COLOURS[n]

    return colours

def sort_program(program):
    numbers = program_to_numbers(program)
    numbers.sort(reverse=True)
    return numbers_to_colours(numbers)

 
COLOURS = {6: 'r', 1: 'o', 2: 'y', 3: 'g', 4: 'b', 5: 'v'}
NUMBERS = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

program = "ryyrbvbrorovryoboroborobvyvvvyyryvroyrboooyyooovbrroroobororrobobooyobrvobyovorovbrvbborvoobvroorrvroyoovvbbvooorrvobyvobvyrobbobrrbyorovbyvrbrrbooryyryrrrrovoyooorrboboyvyorbbooorvborvyyborbboroyrvrrrovrboorrovbrvbrobbvbrrrroorovvoyrrbvoorovvoboorvrrboooybrbrrrooorryrooorbryrorovyyryoyrvrrobbbbovvvorrooroyorovoyryvbvobrbvyorobvyvvyrovrrvvbvbyovvyorrrbyrybyrrrvrrovrovorryoyyrryoorbobrrvovyvrbobrvbvrobrovrbbyoryyoobvorrvboybbobrroyvorooyyovrbbvbyovovooyvbrobobbbyybbrvvrvyrrobbbooovoyovrovbobyvvyrooobyrbvrobvooybvbborooryrbbrvbybrrbroorvbyyyrbvrbyororyrryrrrroyoorryvvyoorbovrvrvbyryvboboroorovvbyryoboroobbbybbovyvorbrvorooovyrbbvoyobvrvvboorroooyyrrbrobyvvbobryorybrbbrrborvybrbroovrbvvrvbvrvrrobovvovoyrrrbyryvooyrobvrboroororovorvrrrorvyoorovvbvrborbrbobrovobvybrovvbboyoooyroorrvroyryvbvoorvbbrbbbbyyryyrovyybororbbrrovvrrvvrrvryoyorororoobvbrboobvvyrbyvbrvrorbvoyyoorovbvybbyoyrrrbvvyvvvboorrrvoyryrvrrrybbvyoybrbbvrvyoobybovroboovororyrbrrboyyvyobrvvvorbobbvybryobrybvooobvroobrrorvyryvobooovbrobrrrvrbyrbbrrvorvvryoyrrrorbvbrbbbovroyvoorooorbvybbobvyyryrvovobrbboy"
sorted_program = sort_program(program)

print("Sorted:", sorted_program)
print("Part 2 distance:", solve_part_one(sorted_program))

