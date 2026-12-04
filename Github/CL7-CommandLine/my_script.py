#CL7 Part II:

def concatenate_strings(string1, string2):
    output = string1 + " " + string2
    return output

name = 'Aayaan'
feature = 'enjoys COGS18!!!'
my_string = concatenate_strings(name, feature.upper())
print(my_string)