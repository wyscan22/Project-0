# _input = input().split()
# _input[0] = int(_input[0])

def shorthand(number):
    abs_number = abs(number)

    if abs_number < 1_000:
        return number
    elif abs_number < 1_000_000:
        # return f"{number / 1_000}K"
        return number
    elif abs_number < 1e+9:
        return f"{number / 1_000_000}M"
    elif abs_number < 1e+12:
        return f"{number / 1e+9}B"
    else:
        return f"{number / 1e+12}T"

def short(number):
    abs_number = abs(number)

    _map = {
        "million" : 1_000_000,
        "billion" : 1e+9,
        "trillion" : 1e+12,
        "quadrillion" : 1e+15,
        "quintillion" : 1e+18,
        "sextillion" : 1e+21,
        "septillion" : 1e+24,
        "octillion" : 1e+27,
        "nonillion" : 1e+30,
        "decillion" : 1e+33,
    }

    suffix = ""
    for i, k in enumerate(_map):
        if abs_number >= _map[k]:
            suffix = k
        else:
            break

    if suffix:
        return f"{number / _map[suffix]} {suffix}"
    else:
        return number

unit_dict = {
    "g": {
        "met": [
            ("μg", 1e-6),
            ("mg", 0.001),
            ("g", 1),
            ("kg", 1_000),
            ("ton", 907_184.74)
        ],
        "imp": [
            ("oz", 28.349523125),
            ("lb", 453.59237),
            ("ton", 907_184.74)
        ]
    },
    "l": {
        "met": [
            ("ml", 0.001),
            ("l", 1),
        ],
        "imp": [
            ("fl oz", 0.029573515625),
            ("pt", 0.47317625),
            ("qt", 0.9463525),
            ("gal", 3.78541)
        ]
    },
    "m": {
        "met": [
            ("nm", 1e-9),
            ("μm", 1e-6),
            ("mm", 0.001),
            ("cm", 0.01),
            ("m", 1),
            ("km", 1_000),
            ("light years", 9_460_536_207_068_016)
        ],
        "imp": [
            ("in", 0.0254),
            ("ft", 0.3048),
            ("yd", 0.9144),
            ("mi", 1_609.344)
        ]
    },
}

def set2base(value):
    indices = ["", "", 0]
    found = False
    for i0, k0 in enumerate(unit_dict):
        d0 = unit_dict[k0]
        indices[0] = k0
        for i1, k1 in enumerate(d0):
            d1 = d0[k1]
            indices[1] = k1
            for i2, e2 in enumerate(d1):
                indices[2] = i2
                if e2[0] == value[1]:
                    found = True
                    break
            if found:
                break
        if found:
            break

    new_value = value[0] * unit_dict[indices[0]][indices[1]][indices[2]][1]
    new_unit = indices[0]
    return [new_value, new_unit]

def display(value, system):
    base_value = set2base(value)

    relevant_table = unit_dict[base_value[1]][system]
    display_unit = relevant_table[0][0]
    display_value = base_value[0]

    for i, e in enumerate(relevant_table):
        if display_value >= e[1]:
            display_unit = e[0]
            if i == len(relevant_table) - 1:
                display_value /= e[1]
        else:
            display_value /= relevant_table[i - 1][1]
            break

    if display_unit == "ton" and display_value != 1:
        display_unit += "s"

    return f"{short(display_value)} {display_unit}"

print(display([9.5e+12, "km"], "met"))

# if len(_input) == 1:
#     print(shorthand(_input[0]))
# len(_input) == 2:
#     print(display(_input, "met"))