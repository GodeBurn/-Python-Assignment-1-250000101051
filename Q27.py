# Q27: Demonstrate the use of int(), float() and str() functions.

text_num = "50"
whole_num = 12
decimal_num = 7.85

converted_int = int(text_num)
converted_float = float(whole_num)
converted_str = str(decimal_num)

print("int('50') ->", converted_int, type(converted_int))
print("float(12) ->", converted_float, type(converted_float))
print("str(7.85) ->", repr(converted_str), type(converted_str))

