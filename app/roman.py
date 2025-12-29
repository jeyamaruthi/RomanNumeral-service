def int_to_roman(n: int) -> str:
    #Base code only for 1 to 255
    mapping = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]

    out = []
    for value, symbol in mapping:
        # Iterate over Roman numeral values from largest to smallest
        q, n = divmod(n, value) #divmod --> function for both division and modulo
        # if q has value
        if q:
            out.append(symbol * q) # append the roman q times
    return "".join(out) # combine all symbols and return