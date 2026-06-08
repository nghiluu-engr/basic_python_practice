def bitShifter(number, condition, numberOfShift):
    if (condition == "left"):
        afterShift = number << numberOfShift
    else:
        afterShift = number >> numberOfShift
    return afterShift
def xor_function(number1, number2):
    after_xor = number1 ^ number2
    return after_xor

my_bitShifter = bitShifter(15, "left", 2)
my_xor_function = xor_function(15, 23)

print(my_bitShifter)
print(my_xor_function)



